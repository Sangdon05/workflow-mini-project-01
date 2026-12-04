from pydantic import BaseModel, Field

from shared.core.model import get_llm

from ..mcp.tools.schemas import ContactUser

# 사용자 입력 텍스트에서 수신자 혹은 이메일을을 가져온다.


class EmailContent(BaseModel):
    title: str = Field(description="이메일 제목", le=200)
    body: str = Field(description="이메일 본문")


class EmailWriteState(BaseModel):
    text: str = Field(description="사용자 요청 문장")
    user: ContactUser | None = Field(None, description="이메일을 수신할 사용자 정보")
    content: EmailContent | None = Field(None, description="이메일 제목과 본문")
    feedback: str | None = Field(
        None, description="이메일 제목과 본문 평가 후 수정 피드백"
    )


def email_extract_node(state: EmailWriteState):
    """입력 문장에서 수신자 이름 혹은 이메일을 추출한다."""


def search_contacts_node(state: EmailWriteState):
    """이름 혹은 이메일로 연락처를 검색하여 연락처를 가져온다. 없다면 추가하는 노드로 분기"""


def sync_contacts_node(state: EmailWriteState):
    """연락처에 없을 경우 추가한다."""


def draft_email_node(state: EmailWriteState):
    """이메일 초안 작성"""


def critique_draft_node(state: EmailWriteState):
    """작성된 초안을 비지니스 이메일 규칙을 기준으로 평가하여 수정 피드백을 준다."""


def refine_draft_node(state: EmailWriteState):
    """수정 피드백을 참고하여 이메일 내용을 보완한다."""


def send_email_node(state: EmailWriteState):
    """검수를 통과한 이메일 내용을 반환한다."""
