import logging
import uuid
from datetime import datetime
from typing import List, Optional

from ai_companion.core.prompts import MEMORY_ANALYSIS_PROMPT
from ai_companion.modules.memory.long_term.vector_store import get_vector_store
from ai_companion.settings import settings
from langchain_core.messages import BaseMessage
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field


class MemoryAnalysis(BaseModel):
    """Result of analyzing a message for memory-worthy content."""

    is_important: bool = Field(
        ...,
        description="Whether the message is important enough to be stored as a memory",
    )
    formatted_memory: Optional[str] = Field(..., description="The formatted memory to be stored")


class MemoryManager:
    """Manager class for handling long-term memory operations."""

    def __init__(self):
        self.vector_store = get_vector_store()
        self.logger = logging.getLogger(__name__)
        self.llm = ChatGroq(
            model=settings.SMALL_TEXT_MODEL_NAME,
            api_key=settings.GROQ_API_KEY,
            temperature=0.1,
            max_retries=2,
        ).with_structured_output(MemoryAnalysis)

    async def _analyze_memory(self, message: str) -> MemoryAnalysis:
        """Analyze a message to determine importance and format if needed."""
        prompt = MEMORY_ANALYSIS_PROMPT.format(message=message)
        return await self.llm.ainvoke(prompt)

    async def extract_and_store_memories(self, message: BaseMessage) -> None:
        """Extract important information from a message and store in vector store."""
        if message.type != "human":
            self.logger.info("memory=extract status=skip reason=non_human")
            return

        content = message.content.strip()
        if content.lower().startswith(("forget ", "forget that ", "please forget ")):
            target = content.split(" ", 1)[1].strip() if " " in content else ""
            if not target:
                self.logger.info("memory=delete status=skip reason=empty_target")
                return
            matches = self.vector_store.search_memories(target, k=1)
            if matches:
                self.delete_memory(matches[0].id)
            else:
                self.logger.info("memory=delete status=not_found query_len=%s", len(target))
            return

        # Analyze the message for importance and formatting
        analysis = await self._analyze_memory(message.content)
        self.logger.info(
            "memory=analyze is_important=%s formatted_len=%s",
            analysis.is_important,
            len(analysis.formatted_memory or ""),
        )
        if analysis.is_important and analysis.formatted_memory:
            self.logger.info(f"Memory analysis result: {analysis}")
            # Check if similar memory exists
            similar = self.vector_store.find_similar_memory(analysis.formatted_memory)
            if similar:
                # Skip storage if we already have a similar memory
                self.logger.info(f"Similar memory already exists: '{analysis.formatted_memory}'")
                return

            # Store new memory
            self.logger.info(f"Storing new memory: '{analysis.formatted_memory}'")
            self.vector_store.store_memory(
                text=analysis.formatted_memory,
                metadata={
                    "id": str(uuid.uuid4()),
                    "timestamp": datetime.now().isoformat(),
                },
            )
        else:
            self.logger.info("memory=extract status=skip reason=not_important")

    def get_relevant_memories(self, context: str) -> List[str]:
        """Retrieve relevant memories based on the current context."""
        memories = self.vector_store.search_memories(context, k=settings.MEMORY_TOP_K)
        self.logger.info("memory=retrieve count=%s", len(memories))
        if memories:
            for memory in memories:
                self.logger.debug(
                    "memory=retrieve id=%s score=%.2f text=%s",
                    memory.id,
                    memory.score or 0.0,
                    memory.text,
                )
        return [memory.text for memory in memories]


    def delete_memory(self, memory_id: str) -> None:
        """Delete a memory by its ID."""
        self.vector_store.delete_memory(memory_id)
        self.logger.info("memory=delete id=%s", memory_id)

    def format_memories_for_prompt(self, memories: List[str]) -> str:
        """Format retrieved memories as bullet points."""
        if not memories:
            return ""
        return "\n".join(f"- {memory}" for memory in memories)


def get_memory_manager() -> MemoryManager:
    """Get a MemoryManager instance."""
    return MemoryManager()
