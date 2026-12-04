from features.api.server import app  # noqa: F401
from features.mcp.server import mcp

if __name__ == "__main__":
    # TODO: transport 방식 정해서 설정 필요
    mcp.run()
