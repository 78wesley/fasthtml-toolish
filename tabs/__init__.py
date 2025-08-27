import importlib
import os


def register_routes(app, log=False):
    tabs_dir = os.path.dirname(__file__)
    for file in os.listdir(tabs_dir):
        if file.endswith(".py") and file != "__init__.py":
            module_name = file[:-3]  # Remove .py extension
            module = importlib.import_module(f"tabs.{module_name}")
            if hasattr(module, "ar"):
                if log:
                    print(f"Registering routes from module: {module_name}")
                    for route in module.ar.routes:
                        methods = ", ".join(route[2])
                        print(f"{route[1]} - [{methods}]")
                module.ar.to_app(app)
