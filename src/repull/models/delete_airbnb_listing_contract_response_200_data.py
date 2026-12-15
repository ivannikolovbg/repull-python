from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="DeleteAirbnbListingContractResponse200Data")



@_attrs_define
class DeleteAirbnbListingContractResponse200Data:
    """ 
        Attributes:
            locale (str):
            deleted (bool):
            contract_deleted (bool): This was the last file: the listing has no contract any more.
     """

    locale: str
    deleted: bool
    contract_deleted: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        locale = self.locale

        deleted = self.deleted

        contract_deleted = self.contract_deleted


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "locale": locale,
            "deleted": deleted,
            "contractDeleted": contract_deleted,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        locale = d.pop("locale")

        deleted = d.pop("deleted")

        contract_deleted = d.pop("contractDeleted")

        delete_airbnb_listing_contract_response_200_data = cls(
            locale=locale,
            deleted=deleted,
            contract_deleted=contract_deleted,
        )


        delete_airbnb_listing_contract_response_200_data.additional_properties = d
        return delete_airbnb_listing_contract_response_200_data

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
