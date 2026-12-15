from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_property_response_200_property_type_0_attributes_check_out_time_type_1 import UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOutTimeType1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOut")



@_attrs_define
class UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOut:
    """ 
        Attributes:
            time (int | None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOutTimeType1):
     """

    time: int | None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOutTimeType1 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        time: int | None | str | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        elif isinstance(self.time, UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOutTimeType1):
            time = self.time.value
        else:
            time = self.time


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if time is not UNSET:
            field_dict["time"] = time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_time(data: object) -> int | None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOutTimeType1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_type_1 = UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOutTimeType1(data)



                return time_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOutTimeType1, data)

        time = _parse_time(d.pop("time", UNSET))


        update_airbnb_property_response_200_property_type_0_attributes_check_out = cls(
            time=time,
        )


        update_airbnb_property_response_200_property_type_0_attributes_check_out.additional_properties = d
        return update_airbnb_property_response_200_property_type_0_attributes_check_out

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
