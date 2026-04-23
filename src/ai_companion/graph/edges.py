import logging

from langgraph.graph import END
from typing_extensions import Literal

from ai_companion.graph.state import AICompanionState
from ai_companion.settings import settings

logger = logging.getLogger(__name__)


def should_summarize_conversation(
    state: AICompanionState,
) -> Literal["summarize_conversation_node", "__end__"]:
    messages = state["messages"]

    if len(messages) > settings.TOTAL_MESSAGES_SUMMARY_TRIGGER:
        logger.info(
            "edge=should_summarize_conversation decision=summarize messages=%s",
            len(messages),
        )
        return "summarize_conversation_node"

    logger.info(
        "edge=should_summarize_conversation decision=end messages=%s",
        len(messages),
    )
    return END


def select_workflow(
    state: AICompanionState,
) -> Literal["conversation_node", "image_node", "audio_node", "debug_node"]:
    workflow = state["workflow"]

    if workflow == "image":
        logger.info("edge=select_workflow decision=image")
        return "image_node"

    elif workflow == "audio":
        logger.info("edge=select_workflow decision=audio")
        return "audio_node"

    elif workflow == "debug":
        logger.info("edge=select_workflow decision=debug")
        return "debug_node"

    else:
        logger.info("edge=select_workflow decision=conversation")
        return "conversation_node"
