from fastmcp import FastMCP
from pydantic import validate_call

from .schemas import ContactProp, ContactUser


def register_contacts_tools(mcp: FastMCP) -> None:

    @mcp.tool()
    @validate_call
    def search_contacts(user: ContactProp) -> ContactUser:
        """이름이나 이메일로 연락처에서 검색한다."""
        # 서버와 api 통신으로 사용자 정보를 가져온다.
        # 단, name, email 둘다 None일경우 오류 발생
        return ContactUser(name="", email="")

    @mcp.tool()
    @validate_call
    def add_contact(user: ContactUser):
        """연락처에 수신자를 등록한다."""
        # 서버와 api 통신으로 사용자를 등록한다.
