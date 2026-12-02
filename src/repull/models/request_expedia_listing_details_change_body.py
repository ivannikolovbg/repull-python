from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.request_expedia_listing_details_change_body_kind import RequestExpediaListingDetailsChangeBodyKind






T = TypeVar("T", bound="RequestExpediaListingDetailsChangeBody")



@_attrs_define
class RequestExpediaListingDetailsChangeBody:
    """ 
        Attributes:
            kind (RequestExpediaListingDetailsChangeBodyKind):
            description (str):
     """

    kind: RequestExpediaListingDetailsChangeBodyKind
    description: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        description = self.description


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "description": description,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = RequestExpediaListingDetailsChangeBodyKind(d.pop("kind"))




        description = d.pop("description")

        request_expedia_listing_details_change_body = cls(
            kind=kind,
            description=description,
        )


        request_expedia_listing_details_change_body.additional_properties = d
        return request_expedia_listing_details_change_body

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
