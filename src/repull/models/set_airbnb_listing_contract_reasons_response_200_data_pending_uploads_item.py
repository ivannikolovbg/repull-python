from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_airbnb_listing_contract_reasons_response_200_data_pending_uploads_item_state import SetAirbnbListingContractReasonsResponse200DataPendingUploadsItemState
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="SetAirbnbListingContractReasonsResponse200DataPendingUploadsItem")



@_attrs_define
class SetAirbnbListingContractReasonsResponse200DataPendingUploadsItem:
    """ 
        Attributes:
            upload_id (str):  Example: ctu_6f1c2a9d4b7e8a0c3d5f1e2b.
            locale (str):  Example: fr.
            state (SetAirbnbListingContractReasonsResponse200DataPendingUploadsItemState):
            original_file_name (str):
            replaces_active_file (bool):
            started_at (datetime.datetime):
            next_check_at (datetime.datetime | None):
     """

    upload_id: str
    locale: str
    state: SetAirbnbListingContractReasonsResponse200DataPendingUploadsItemState
    original_file_name: str
    replaces_active_file: bool
    started_at: datetime.datetime
    next_check_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        upload_id = self.upload_id

        locale = self.locale

        state = self.state.value

        original_file_name = self.original_file_name

        replaces_active_file = self.replaces_active_file

        started_at = self.started_at.isoformat()

        next_check_at: None | str
        if isinstance(self.next_check_at, datetime.datetime):
            next_check_at = self.next_check_at.isoformat()
        else:
            next_check_at = self.next_check_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "uploadId": upload_id,
            "locale": locale,
            "state": state,
            "originalFileName": original_file_name,
            "replacesActiveFile": replaces_active_file,
            "startedAt": started_at,
            "nextCheckAt": next_check_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        upload_id = d.pop("uploadId")

        locale = d.pop("locale")

        state = SetAirbnbListingContractReasonsResponse200DataPendingUploadsItemState(d.pop("state"))




        original_file_name = d.pop("originalFileName")

        replaces_active_file = d.pop("replacesActiveFile")

        started_at = isoparse(d.pop("startedAt"))




        def _parse_next_check_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_check_at_type_0 = isoparse(data)



                return next_check_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        next_check_at = _parse_next_check_at(d.pop("nextCheckAt"))


        set_airbnb_listing_contract_reasons_response_200_data_pending_uploads_item = cls(
            upload_id=upload_id,
            locale=locale,
            state=state,
            original_file_name=original_file_name,
            replaces_active_file=replaces_active_file,
            started_at=started_at,
            next_check_at=next_check_at,
        )


        set_airbnb_listing_contract_reasons_response_200_data_pending_uploads_item.additional_properties = d
        return set_airbnb_listing_contract_reasons_response_200_data_pending_uploads_item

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
