from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="SetAirbnbListingContractReasonsResponse200DataFilesItem")



@_attrs_define
class SetAirbnbListingContractReasonsResponse200DataFilesItem:
    """ 
        Attributes:
            locale (str):  Example: en.
            status (str): Airbnb's status of the file, lower-cased: `active` once it passed Airbnb's check, otherwise still
                in review (`pending`). A file that failed the check is not listed. Handle unknown values. Example: active.
            original_file_name (None | str):  Example: rental-agreement.pdf.
            serving_uri (None | str): Where guests download the file.
     """

    locale: str
    status: str
    original_file_name: None | str
    serving_uri: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        locale = self.locale

        status = self.status

        original_file_name: None | str
        original_file_name = self.original_file_name

        serving_uri: None | str
        serving_uri = self.serving_uri


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "locale": locale,
            "status": status,
            "originalFileName": original_file_name,
            "servingUri": serving_uri,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        locale = d.pop("locale")

        status = d.pop("status")

        def _parse_original_file_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        original_file_name = _parse_original_file_name(d.pop("originalFileName"))


        def _parse_serving_uri(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        serving_uri = _parse_serving_uri(d.pop("servingUri"))


        set_airbnb_listing_contract_reasons_response_200_data_files_item = cls(
            locale=locale,
            status=status,
            original_file_name=original_file_name,
            serving_uri=serving_uri,
        )


        set_airbnb_listing_contract_reasons_response_200_data_files_item.additional_properties = d
        return set_airbnb_listing_contract_reasons_response_200_data_files_item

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
