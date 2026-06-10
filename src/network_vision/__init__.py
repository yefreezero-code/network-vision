"""Network Vision package entry points."""

def main():
    """Application entry point."""
    from .app import main as app_main
    return app_main()


__all__ = ["main"]
