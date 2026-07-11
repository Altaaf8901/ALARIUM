import json
import os
from pathlib import Path
from typing import Annotated

import typer

from alarium import __version__
from alarium.config import load_settings
from alarium.demo import run_demo
from alarium.logging import configure_logging
from alarium.reporting.cli import report_app

app = typer.Typer(
    name="alarium",
    help="ALARIUM probabilistic market intelligence and paper-trading CLI.",
    no_args_is_help=True,
)
app.add_typer(report_app, name="report")


@app.command()
def version() -> None:
    """Print the installed ALARIUM version."""
    typer.echo(__version__)


@app.command("config-check")
def config_check(
    config: Annotated[
        Path | None,
        typer.Option("--config", help="Optional YAML overlay."),
    ] = None,
) -> None:
    """Load and validate configuration."""
    settings = load_settings(config)
    typer.echo(settings.model_dump_json(indent=2))


@app.command()
def demo(
    config: Annotated[
        Path | None,
        typer.Option("--config", help="Optional YAML overlay."),
    ] = None,
) -> None:
    """Run a synthetic, deterministic paper-decision example."""
    settings = load_settings(config)
    configure_logging(settings.log_level)
    result = run_demo(settings)
    payload = {
        "decision": result.decision.model_dump(mode="json"),
        "order": result.order.model_dump(mode="json") if result.order else None,
        "receipt": result.receipt.model_dump(mode="json") if result.receipt else None,
    }
    typer.echo(json.dumps(payload, indent=2))


@app.command()
def api(
    host: Annotated[str, typer.Option(help="Bind host.")] = "127.0.0.1",
    port: Annotated[int, typer.Option(help="Bind port.")] = 8000,
    reload: Annotated[bool, typer.Option(help="Enable development reload.")] = False,
    config: Annotated[
        Path | None,
        typer.Option("--config", help="Optional YAML overlay."),
    ] = None,
) -> None:
    """Run the FastAPI application."""
    import uvicorn

    from alarium.api.app import create_app

    settings = load_settings(config)
    configure_logging(settings.log_level)
    if reload:
        if config is not None:
            os.environ["ALARIUM_CONFIG"] = str(config.expanduser().resolve())
        uvicorn.run("alarium.api.app:app", host=host, port=port, reload=True)
        return
    uvicorn.run(create_app(settings), host=host, port=port, reload=False)


if __name__ == "__main__":
    app()
