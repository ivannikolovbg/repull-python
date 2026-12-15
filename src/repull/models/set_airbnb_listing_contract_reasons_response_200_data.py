from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.set_airbnb_listing_contract_reasons_response_200_data_files_item import SetAirbnbListingContractReasonsResponse200DataFilesItem
  from ..models.set_airbnb_listing_contract_reasons_response_200_data_pending_uploads_item import SetAirbnbListingContractReasonsResponse200DataPendingUploadsItem
  from ..models.set_airbnb_listing_contract_reasons_response_200_data_reasons_item import SetAirbnbListingContractReasonsResponse200DataReasonsItem





T = TypeVar("T", bound="SetAirbnbListingContractReasonsResponse200Data")



@_attrs_define
class SetAirbnbListingContractReasonsResponse200Data:
    """ 
        Attributes:
            listing_id (str):  Example: 6250.
            airbnb_listing_id (str):  Example: 1287102331028457223.
            has_contract (bool): The listing has a contract on Airbnb (reasons or at least one file).
            reasons (list[SetAirbnbListingContractReasonsResponse200DataReasonsItem]):
            available_reason_types (list[str]): The reasons Airbnb lets this listing use (it depends on the country and on
                Luxe). Example: ['required_by_law_or_hoa', 'optional_amenities', 'monthly_stays'].
            files (list[SetAirbnbListingContractReasonsResponse200DataFilesItem]):
            pending_uploads (list[SetAirbnbListingContractReasonsResponse200DataPendingUploadsItem]): Files uploaded through
                Repull that Airbnb is still checking.
     """

    listing_id: str
    airbnb_listing_id: str
    has_contract: bool
    reasons: list[SetAirbnbListingContractReasonsResponse200DataReasonsItem]
    available_reason_types: list[str]
    files: list[SetAirbnbListingContractReasonsResponse200DataFilesItem]
    pending_uploads: list[SetAirbnbListingContractReasonsResponse200DataPendingUploadsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_airbnb_listing_contract_reasons_response_200_data_files_item import SetAirbnbListingContractReasonsResponse200DataFilesItem
        from ..models.set_airbnb_listing_contract_reasons_response_200_data_pending_uploads_item import SetAirbnbListingContractReasonsResponse200DataPendingUploadsItem
        from ..models.set_airbnb_listing_contract_reasons_response_200_data_reasons_item import SetAirbnbListingContractReasonsResponse200DataReasonsItem
        listing_id = self.listing_id

        airbnb_listing_id = self.airbnb_listing_id

        has_contract = self.has_contract

        reasons = []
        for reasons_item_data in self.reasons:
            reasons_item = reasons_item_data.to_dict()
            reasons.append(reasons_item)



        available_reason_types = self.available_reason_types



        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)



        pending_uploads = []
        for pending_uploads_item_data in self.pending_uploads:
            pending_uploads_item = pending_uploads_item_data.to_dict()
            pending_uploads.append(pending_uploads_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "airbnbListingId": airbnb_listing_id,
            "hasContract": has_contract,
            "reasons": reasons,
            "availableReasonTypes": available_reason_types,
            "files": files,
            "pendingUploads": pending_uploads,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_airbnb_listing_contract_reasons_response_200_data_files_item import SetAirbnbListingContractReasonsResponse200DataFilesItem
        from ..models.set_airbnb_listing_contract_reasons_response_200_data_pending_uploads_item import SetAirbnbListingContractReasonsResponse200DataPendingUploadsItem
        from ..models.set_airbnb_listing_contract_reasons_response_200_data_reasons_item import SetAirbnbListingContractReasonsResponse200DataReasonsItem
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        airbnb_listing_id = d.pop("airbnbListingId")

        has_contract = d.pop("hasContract")

        reasons = []
        _reasons = d.pop("reasons")
        for reasons_item_data in (_reasons):
            reasons_item = SetAirbnbListingContractReasonsResponse200DataReasonsItem.from_dict(reasons_item_data)



            reasons.append(reasons_item)


        available_reason_types = cast(list[str], d.pop("availableReasonTypes"))


        files = []
        _files = d.pop("files")
        for files_item_data in (_files):
            files_item = SetAirbnbListingContractReasonsResponse200DataFilesItem.from_dict(files_item_data)



            files.append(files_item)


        pending_uploads = []
        _pending_uploads = d.pop("pendingUploads")
        for pending_uploads_item_data in (_pending_uploads):
            pending_uploads_item = SetAirbnbListingContractReasonsResponse200DataPendingUploadsItem.from_dict(pending_uploads_item_data)



            pending_uploads.append(pending_uploads_item)


        set_airbnb_listing_contract_reasons_response_200_data = cls(
            listing_id=listing_id,
            airbnb_listing_id=airbnb_listing_id,
            has_contract=has_contract,
            reasons=reasons,
            available_reason_types=available_reason_types,
            files=files,
            pending_uploads=pending_uploads,
        )


        set_airbnb_listing_contract_reasons_response_200_data.additional_properties = d
        return set_airbnb_listing_contract_reasons_response_200_data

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
