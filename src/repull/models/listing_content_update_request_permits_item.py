from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListingContentUpdateRequestPermitsItem")



@_attrs_define
class ListingContentUpdateRequestPermitsItem:
    """ 
        Attributes:
            number (str):  Example: 12345/AL.
            regulatory_body (None | str | Unset): Who issued it, as Airbnb names the regulatory body. Needed for Airbnb.
                Example: lisbon.
            regulation_type (None | str | Unset): Airbnb's regulation type, when the body has several. Example:
                registration.
     """

    number: str
    regulatory_body: None | str | Unset = UNSET
    regulation_type: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        regulatory_body: None | str | Unset
        if isinstance(self.regulatory_body, Unset):
            regulatory_body = UNSET
        else:
            regulatory_body = self.regulatory_body

        regulation_type: None | str | Unset
        if isinstance(self.regulation_type, Unset):
            regulation_type = UNSET
        else:
            regulation_type = self.regulation_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
        })
        if regulatory_body is not UNSET:
            field_dict["regulatoryBody"] = regulatory_body
        if regulation_type is not UNSET:
            field_dict["regulationType"] = regulation_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        def _parse_regulatory_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        regulatory_body = _parse_regulatory_body(d.pop("regulatoryBody", UNSET))


        def _parse_regulation_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        regulation_type = _parse_regulation_type(d.pop("regulationType", UNSET))


        listing_content_update_request_permits_item = cls(
            number=number,
            regulatory_body=regulatory_body,
            regulation_type=regulation_type,
        )


        listing_content_update_request_permits_item.additional_properties = d
        return listing_content_update_request_permits_item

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
