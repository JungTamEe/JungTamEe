import reflex as rx

class Textfield(rx.State):
    blur: str="여기에 GitHub 주소를 입력해주세요 (예:https://github.com/...)"
    info: str="정탐이는 SecureCoding을 지원합니다."
    warning: str="[오류!] 올바른 주소를 입력해주세요."
    bttn_tip: str="검사하기"

class FormInputState(rx.State):
    form_data: dict={}
    bttn_color: str="gray"
    bttn_disabled: bool=True

    def handle_submit(self, form_data: dict):
        self.form_data = form_data
        self.bttn_color: str="gray"
        self.bttn_disabled: bool=True

    def handle_change(self):
        self.bttn_color: str="#171E4C"
        self.bttn_disabled: bool=False

def card() -> rx.Component:
    return rx.hstack(
        rx.card(
            rx.text("Secure Coding 이란?")
        ),
        rx.card(
            rx.text("정탐이는 무엇인가요?"),
        ),
        rx.card(
            rx.text("어떻게 사용하나요?"),
        ),
        padding_top="2em",
    )

def home() -> rx.Component:
    return rx.container(
        rx.color_mode.button(position="bottom-left"),
        rx.vstack(
            rx.image("/정탐이.svg", width="30%"),
            
            rx.form.root(
                rx.hstack(
                    rx.input(
                        placeholder=Textfield.blur,
                        name="url",
                        type="url",
                        required=True,
                        size="3",
                        width="60vw", # viwport width
                        height="5vh",
                        border_radius="1em",
                        on_change=FormInputState.handle_change
                    ),
                    rx.tooltip(
                        rx.button(
                            rx.image("/자물쇠.svg", width="80%", height="80%"),
                            type="submit",
                            background=FormInputState.bttn_color,
                            disabled=FormInputState.bttn_disabled,
                            _hover={"opacity" : 0.8},
                            height="5vh",
                            border_radius="1em",
                        ),
                        content=Textfield.bttn_tip
                    ),
                    justify="center", # ? 수직중간이라 생각했는데 가로 중간으로 맞춰짐
                ),
                on_submit=FormInputState.handle_submit,
                reset_on_submit=True,
            ),

            rx.text(Textfield.info),

            rx.badge(
                FormInputState.form_data.to_string(),
            ),

            # card(),

            justify="center", # 수직 중간
            align="center", # 가로 중간
            min_height="85vh",
        )
    )