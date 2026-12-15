from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.upload_airbnb_listing_contract_body_reasons_item import UploadAirbnbListingContractBodyReasonsItem





T = TypeVar("T", bound="UploadAirbnbListingContractBody")



@_attrs_define
class UploadAirbnbListingContractBody:
    """ 
        Attributes:
            file_url (str): A public `https://` link to the PDF. A signed S3/GCS/Supabase URL valid for a few minutes works.
                Example: https://example.com/agreement.pdf.
            file_name (str | Unset): The name guests see. Defaults to the last part of the URL. Example: Rental
                agreement.pdf.
            reasons (list[UploadAirbnbListingContractBodyReasonsItem] | Unset): Required on the listing's first file.
                Optional later.
     """

    file_url: str
    file_name: str | Unset = UNSET
    reasons: list[UploadAirbnbListingContractBodyReasonsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.upload_airbnb_listing_contract_body_reasons_item import UploadAirbnbListingContractBodyReasonsItem
        file_url = self.file_url

        file_name = self.file_name

        reasons: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reasons, Unset):
            reasons = []
            for reasons_item_data in self.reasons:
                reasons_item = reasons_item_data.to_dict()
                reasons.append(reasons_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "fileUrl": file_url,
        })
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if reasons is not UNSET:
            field_dict["reasons"] = reasons

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.upload_airbnb_listing_contract_body_reasons_item import UploadAirbnbListingContractBodyReasonsItem
        d = dict(src_dict)
        file_url = d.pop("fileUrl")

        file_name = d.pop("fileName", UNSET)

        _reasons = d.pop("reasons", UNSET)
        reasons: list[UploadAirbnbListingContractBodyReasonsItem] | Unset = UNSET
        if _reasons is not UNSET:
            reasons = []
            for reasons_item_data in _reasons:
                reasons_item = UploadAirbnbListingContractBodyReasonsItem.from_dict(reasons_item_data)



                reasons.append(reasons_item)


        upload_airbnb_listing_contract_body = cls(
            file_url=file_url,
            file_name=file_name,
            reasons=reasons,
        )


        upload_airbnb_listing_contract_body.additional_properties = d
        return upload_airbnb_listing_contract_body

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
