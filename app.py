from config import config
from ui.interface import build_interface


def main() -> None:
    demo = build_interface()
    demo.launch(
        server_name=config.gradio_host,
        server_port=config.gradio_port,
        share=config.gradio_share,
    )


if __name__ == "__main__":
    main()
