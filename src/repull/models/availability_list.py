from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.availability_list_errors_item import AvailabilityListErrorsItem
  from ..models.channel_availability import ChannelAvailability
  from ..models.property_availability import PropertyAvailability





T = TypeVar("T", bound="AvailabilityList")



@_attrs_define
class AvailabilityList:
    """ 
        Attributes:
            data (list[ChannelAvailability | PropertyAvailability]): One entry per listing that could be read, in the order
                asked: what `GET /v1/availability/{propertyId}` returns for it.
            errors (list[AvailabilityListErrorsItem]): One entry per listing that could not be read. The other listings
                still answer.
     """

    data: list[ChannelAvailability | PropertyAvailability]
    errors: list[AvailabilityListErrorsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.availability_list_errors_item import AvailabilityListErrorsItem
        from ..models.channel_availability import ChannelAvailability
        from ..models.property_availability import PropertyAvailability
        data = []
        for data_item_data in self.data:
            data_item: dict[str, Any]
            if isinstance(data_item_data, PropertyAvailability):
                data_item = data_item_data.to_dict()
            else:
                data_item = data_item_data.to_dict()

            data.append(data_item)



        errors = []
        for errors_item_data in self.errors:
            errors_item = errors_item_data.to_dict()
            errors.append(errors_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
            "errors": errors,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.availability_list_errors_item import AvailabilityListErrorsItem
        from ..models.channel_availability import ChannelAvailability
        from ..models.property_availability import PropertyAvailability
        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in (_data):
            def _parse_data_item(data: object) -> ChannelAvailability | PropertyAvailability:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    data_item_type_0 = PropertyAvailability.from_dict(data)



                    return data_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                data_item_type_1 = ChannelAvailability.from_dict(data)



                return data_item_type_1

            data_item = _parse_data_item(data_item_data)

            data.append(data_item)


        errors = []
        _errors = d.pop("errors")
        for errors_item_data in (_errors):
            errors_item = AvailabilityListErrorsItem.from_dict(errors_item_data)



            errors.append(errors_item)


        availability_list = cls(
            data=data,
            errors=errors,
        )


        availability_list.additional_properties = d
        return availability_list

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
