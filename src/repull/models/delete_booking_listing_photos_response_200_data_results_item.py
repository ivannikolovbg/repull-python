from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="DeleteBookingListingPhotosResponse200DataResultsItem")



@_attrs_define
class DeleteBookingListingPhotosResponse200DataResultsItem:
    """ 
        Attributes:
            photo_id (str | Unset):
            ok (bool | Unset):
            reason (str | Unset):
     """

    photo_id: str | Unset = UNSET
    ok: bool | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        photo_id = self.photo_id

        ok = self.ok

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if photo_id is not UNSET:
            field_dict["photoId"] = photo_id
        if ok is not UNSET:
            field_dict["ok"] = ok
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        photo_id = d.pop("photoId", UNSET)

        ok = d.pop("ok", UNSET)

        reason = d.pop("reason", UNSET)

        delete_booking_listing_photos_response_200_data_results_item = cls(
            photo_id=photo_id,
            ok=ok,
            reason=reason,
        )


        delete_booking_listing_photos_response_200_data_results_item.additional_properties = d
        return delete_booking_listing_photos_response_200_data_results_item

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
