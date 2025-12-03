import warnings
from typing import Any, List, Optional, Union, no_type_check

from django.db.models import Model as DjangoModel
from pydantic.dataclasses import dataclass

from ninja.errors import ConfigError
from ninja.orm.factory import create_schema
from ninja.schema import ResolverMetaclass, Schema

_is_modelschema_class_defined = False


@dataclass
class MetaConf:
    model: Any
    fields: Optional[List[str]] = None
    exclude: Union[List[str], str, None] = None
    fields_optional: Union[List[str], str, None] = None

    @staticmethod
    def from_schema_class(name: str, namespace: dict) -> "MetaConf":
        if "Meta" in namespace:
            meta = namespace["Meta"]
            model = meta.model
            fields = getattr(meta, "fields", None)
            exclude = getattr(meta, "exclude", None)
            optional_fields = getattr(meta, "fields_optional", None)

        elif "Config" in namespace:
            config = namespace["Config"]
            model = config.model
            fields = getattr(config, "model_fields", None)
            exclude = getattr(config, "model_exclude", None)
            optional_fields = getattr(config, "model_fields_optional", None)

            warnings.warn(
                "The use of `Config` class is deprecated for ModelSchema, use 'Meta' instead",
                DeprecationWarning,
                stacklevel=2,
            )

        else:
            raise ConfigError(
                f"ModelSchema class '{name}' requires a 'Meta' (or a 'Config') subclass"
            )

        assert issubclass(model, DjangoModel)

        if not fields and not exclude:
            raise ConfigError(
                "Creating a ModelSchema without either the 'fields' attribute"
                " or the 'exclude' attribute is prohibited"
            )

        if fields == "__all__":
            fields = None
            # ^ when None is passed to create_schema - all fields are selected

        return MetaConf(
            model=model,
            fields=fields,
            exclude=exclude,
            fields_optional=optional_fields,
        )  # type: ignore


class ModelSchemaMetaclass(ResolverMetaclass):
    @no_type_check
    def __new__(mcs, name: str, bases: tuple, namespace: dict, **kwargs):
        """TODO: Implement this function"""
        global _is_modelschema_class_defined
    
        if not _is_modelschema_class_defined:
            # This is the ModelSchema class itself being created, skip processing
            return super().__new__(mcs, name, bases, namespace, **kwargs)
    
        # For regular model schema classes
        meta = MetaConf.from_schema_class(name, namespace)
        schema = create_schema(
            model=meta.model,
            name=name,
            fields=meta.fields,
            exclude=meta.exclude,
            optional_fields=meta.fields_optional,
            base_schema=ModelSchema,
        )
    
        # Update the namespace with the schema fields
        namespace.update(schema.__dict__)
    
        # Create and return the new class
        return super().__new__(mcs, name, bases, namespace, **kwargs)


class ModelSchema(Schema, metaclass=ModelSchemaMetaclass):
    pass


_is_modelschema_class_defined = True
