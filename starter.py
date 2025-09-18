from mcp.server.fastmcp import FastMCP
mcp = FastMCP("Weather")

#1 Tool Implementation
@mcp.tool()
def get_weather(location: str) -> str:
    """Get the cureent weather from a specified location."""
    return f"Weather in {location}: Sunny, 72F"

#2 Resource
@mcp.resource("weather://{location}")
def weather_resource(location: str) -> str:
    """Provide weather data as resource."""
    return f"Weather data for {location}: Sunny, 72F"

#3 Prompt
@mcp.prompt()

def weather_report(location: str) -> str:
    """Create aweather report prompt."""
    return f"You are a weather reporter. Weather report for {location}?"

# Running server
if __name__ == "__main__":
    mcp.run()


# source .venv/bin/activate