# # from app.core.logger import logger
# # from app.core.registry import registry

# # from app.infrastructure.providers.ai.openai_provider import OpenAIProvider
# # from app.infrastructure.providers.ai.gemini_provider import GeminiProvider


# # class PluginLoader:
# #     """
# #     Loads and registers all providers.
# #     """

# #     @staticmethod
# #     def load() -> None:
# #         providers = [
# #             OpenAIProvider(),
# #             GeminiProvider(),
# #         ]

# #         for provider in providers:
# #             registry.register(provider)
# #             logger.info(
# #                 "Registered %s provider: %s",
# #                 provider.provider_type.value,
# #                 provider.display_name,
# #             )

# import importlib
# import pkgutil

# from app.core.logger import logger
# from app.core.registry import registry


# class PluginLoader:

#     @staticmethod
#     def load() -> None:

#         packages = [
#             "plugins.ai",
#             "plugins.jobs",
#             "plugins.automation",
#         ]

#         for package in packages:

#             module = importlib.import_module(package)

#             for _, name, _ in pkgutil.iter_modules(module.__path__):

#                 plugin_module = importlib.import_module(
#                     f"{package}.{name}.plugin"
#                 )

#                 for obj in plugin_module.__dict__.values():

#                     if (
#                         isinstance(obj, type)
#                         and obj.__name__.endswith("Plugin")
#                     ):
#                         plugin = obj()
#                         plugin.register(registry)

#                         logger.info(
#                             "Loaded plugin: %s",
#                             obj.__name__,
#                         )

import importlib
import pkgutil

from app.core.logger import logger
from app.core.registry import registry
from app.domain.providers.plugin import Plugin

from plugins.ai.openai import plugin


class PluginLoader:

    @staticmethod
    def load() -> None:
        packages = [
            "plugins.ai",
            "plugins.jobs",
            "plugins.automation",
        ]

        for package in packages:
            logger.info("Scanning package: %s", package)

            module = importlib.import_module(package)

            logger.info("Module path: %s", list(module.__path__))

            for _, name, ispkg in pkgutil.iter_modules(module.__path__):
                logger.info("Found: %s (package=%s)", name, ispkg)

                # plugin_module = importlib.import_module(
                #     f"{package}.{name}.plugin"
                # )
                

                # logger.info("Imported: %s", plugin_module)
                
                plugin_module = importlib.import_module(
                     f"{package}.{name}.plugin"
                )

                logger.info("Imported: %s", plugin_module)

                # Find all Plugin classes in the module
                for obj_name, obj in plugin_module.__dict__.items():

                    if (
                        isinstance(obj, type)
                        and issubclass(obj, Plugin)
                        and obj is not Plugin
                    ):
                        logger.info("Registering: %s", obj.__name__)

                        plugin = obj()

                        plugin.register(registry)

                        logger.info("Loaded plugin: %s", obj.__name__)

                        # logger.info("Found class: %s", obj.__name__)

                        # if obj.__name__.endswith("Plugin"):

                        #     logger.info("Registering: %s", obj.__name__)

                        #     plugin = obj()

                        #     plugin.register(registry)

                        #     logger.info("Loaded plugin: %s", obj.__name__)