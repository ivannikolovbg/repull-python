from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AvailabilityListErrorsItem")



@_attrs_define
class AvailabilityListErrorsItem:
    """ 
        Attributes:
            property_id (str | Unset):
            status (int | Unset): The status `GET /v1/availability/{propertyId}` would answer.
            code (str | Unset):  Example: channel_source_not_available.
            message (str | Unset):
            fix (str | Unset):
            docs_url (str | Unset):
     """

    property_id: str | Unset = UNSET
    status: int | Unset = UNSET
    code: str | Unset = UNSET
    message: str | Unset = UNSET
    fix: str | Unset = UNSET
    docs_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        property_id = self.property_id

        status = self.status

        code = self.code

        message = self.message

        fix = self.fix

        docs_url = self.docs_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if status is not UNSET:
            field_dict["status"] = status
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message
        if fix is not UNSET:
            field_dict["fix"] = fix
        if docs_url is not UNSET:
            field_dict["docs_url"] = docs_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        status = d.pop("status", UNSET)

        code = d.pop("code", UNSET)

        message = d.pop("message", UNSET)

        fix = d.pop("fix", UNSET)

        docs_url = d.pop("docs_url", UNSET)

        availability_list_errors_item = cls(
            property_id=property_id,
            status=status,
            code=code,
            message=message,
            fix=fix,
            docs_url=docs_url,
        )


        availability_list_errors_item.additional_properties = d
        return availability_list_errors_item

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
