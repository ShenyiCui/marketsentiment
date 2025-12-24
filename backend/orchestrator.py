"""
Orchestrator for LLM interactions with tool calling support.
Handles the loop: send messages -> process tool calls -> get final response.
"""

import os
import json
from openai import OpenAI
from tools import TOOL_DEFINITIONS, TOOL_MAP


# Default model - easy to change here
DEFAULT_MODEL = "gpt-4o-mini"

# Maximum iterations to prevent infinite loops
MAX_ITERATIONS = 10


class ChatOrchestrator:
    """Orchestrates chat interactions with LLM and tool execution."""
    
    def __init__(self, api_key: str = None, model: str = DEFAULT_MODEL):
        """
        Initialize the orchestrator.
        
        Args:
            api_key: OpenAI API key (reads from env if not provided)
            model: Model to use for chat completions
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = model
    
    def process_chat(self, messages: list[dict]) -> str:
        """
        Process a chat conversation with tool calling support.
        
        Args:
            messages: List of message dicts with 'role' and 'content'
        
        Returns:
            Final text response from the model
        """
        # Create a mutable copy of messages for the orchestration loop
        conversation = messages.copy()
        
        # Orchestration loop
        for iteration in range(MAX_ITERATIONS):
            # Call the OpenAI API with tools
            response = self.client.chat.completions.create(
                model=self.model,
                messages=conversation,
                tools=TOOL_DEFINITIONS,
                tool_choice="auto"
            )
            
            # Get the assistant's message
            assistant_message = response.choices[0].message
            
            # Check if we have a finish reason of 'stop' (no tool calls)
            if response.choices[0].finish_reason == "stop":
                # Return the final text response
                return assistant_message.content or ""
            
            # Add assistant's message to conversation (including tool calls)
            conversation.append({
                "role": "assistant",
                "content": assistant_message.content,
                "tool_calls": [tc.model_dump() for tc in assistant_message.tool_calls] if assistant_message.tool_calls else None
            })
            
            # Check if the model wants to call tools
            if assistant_message.tool_calls:
                # Execute each tool call
                for tool_call in assistant_message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    # Execute the tool function
                    if function_name in TOOL_MAP:
                        try:
                            result = TOOL_MAP[function_name](**function_args)
                            result_str = json.dumps(result)
                        except Exception as e:
                            result_str = json.dumps({"error": str(e)})
                    else:
                        result_str = json.dumps({"error": f"Unknown function: {function_name}"})
                    
                    # Add tool result to conversation
                    conversation.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result_str
                    })
            else:
                # No tool calls but not finished - shouldn't happen, but handle it
                return assistant_message.content or ""
        
        # If we hit max iterations, return the last message
        return "Maximum iterations reached. Please try rephrasing your question."
