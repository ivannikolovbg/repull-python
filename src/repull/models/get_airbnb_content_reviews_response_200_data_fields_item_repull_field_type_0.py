from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0")



@_attrs_define
class GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0:
    """ The Repull field that holds the text Airbnb reviewed. `null` for a field Repull does not map yet.

        Attributes:
            name (str | Unset):  Example: houseRules.
            read (str | Unset):  Example: GET /v1/channels/airbnb/listings/6250/house-rules.
            write (None | str | Unset): Where to change the text through Repull, or `null` when it is changed in Airbnb.
                Example: PUT /v1/channels/airbnb/listings/6250/house-rules.
     """

    name: str | Unset = UNSET
    read: str | Unset = UNSET
    write: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        read = self.read

        write: None | str | Unset
        if isinstance(self.write, Unset):
            write = UNSET
        else:
            write = self.write


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if read is not UNSET:
            field_dict["read"] = read
        if write is not UNSET:
            field_dict["write"] = write

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        read = d.pop("read", UNSET)

        def _parse_write(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        write = _parse_write(d.pop("write", UNSET))


        get_airbnb_content_reviews_response_200_data_fields_item_repull_field_type_0 = cls(
            name=name,
            read=read,
            write=write,
        )


        get_airbnb_content_reviews_response_200_data_fields_item_repull_field_type_0.additional_properties = d
        return get_airbnb_content_reviews_response_200_data_fields_item_repull_field_type_0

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
