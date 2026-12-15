from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.upload_airbnb_listing_contract_response_202_data_state import UploadAirbnbListingContractResponse202DataState
from typing import cast






T = TypeVar("T", bound="UploadAirbnbListingContractResponse202Data")



@_attrs_define
class UploadAirbnbListingContractResponse202Data:
    """ 
        Attributes:
            upload_id (str): Names this upload on `listing.contract.status_changed` and in `pendingUploads`. Example:
                ctu_6f1c2a9d4b7e8a0c3d5f1e2b.
            state (UploadAirbnbListingContractResponse202DataState):
            locale (str):  Example: en.
            original_file_name (str): The name guests see: `fileName`, else the last part of the URL. Always ends in `.pdf`.
                Example: agreement.pdf.
            replaces_active_file (bool): The language already had an active file. It stays live until the new one passes the
                check, then is replaced.
            reasons_applied (bool): The `reasons` sent were set on the contract.
            airbnb_status (None | str): Airbnb's status of the new file right after the upload. Example: pending.
            next_step (str):
     """

    upload_id: str
    state: UploadAirbnbListingContractResponse202DataState
    locale: str
    original_file_name: str
    replaces_active_file: bool
    reasons_applied: bool
    airbnb_status: None | str
    next_step: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        upload_id = self.upload_id

        state = self.state.value

        locale = self.locale

        original_file_name = self.original_file_name

        replaces_active_file = self.replaces_active_file

        reasons_applied = self.reasons_applied

        airbnb_status: None | str
        airbnb_status = self.airbnb_status

        next_step = self.next_step


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "uploadId": upload_id,
            "state": state,
            "locale": locale,
            "originalFileName": original_file_name,
            "replacesActiveFile": replaces_active_file,
            "reasonsApplied": reasons_applied,
            "airbnbStatus": airbnb_status,
            "nextStep": next_step,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        upload_id = d.pop("uploadId")

        state = UploadAirbnbListingContractResponse202DataState(d.pop("state"))




        locale = d.pop("locale")

        original_file_name = d.pop("originalFileName")

        replaces_active_file = d.pop("replacesActiveFile")

        reasons_applied = d.pop("reasonsApplied")

        def _parse_airbnb_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        airbnb_status = _parse_airbnb_status(d.pop("airbnbStatus"))


        next_step = d.pop("nextStep")

        upload_airbnb_listing_contract_response_202_data = cls(
            upload_id=upload_id,
            state=state,
            locale=locale,
            original_file_name=original_file_name,
            replaces_active_file=replaces_active_file,
            reasons_applied=reasons_applied,
            airbnb_status=airbnb_status,
            next_step=next_step,
        )


        upload_airbnb_listing_contract_response_202_data.additional_properties = d
        return upload_airbnb_listing_contract_response_202_data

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
