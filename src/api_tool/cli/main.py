
import typer

app = typer.Typer(help="API Automation Tool CLI")

@app.command()
def ingest(spec: str = typer.Option(..., help="OpenAPI spec path"),
          out: str = typer.Option(..., help="Output Excel workbook path")):
    typer.echo(f"[stub] Ingesting {spec} -> {out}")

@app.command()
def run(config: str = typer.Option("config/config.yaml", help="Config file"),
        workbook: str = typer.Option(..., help="Workbook to execute"),
        env: str = typer.Option("qa", help="Environment")):
    typer.echo(f"[stub] Running {workbook} with {config} in env={env}")

@app.command()
def rules(cmd: str = typer.Argument("compile")):
    typer.echo(f"[stub] Rules command: {cmd}")

if __name__ == "__main__":
    app()
