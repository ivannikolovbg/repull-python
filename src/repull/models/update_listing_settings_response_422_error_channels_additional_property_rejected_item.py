from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_response_422_error_channels_additional_property_rejected_item_field import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItemField






T = TypeVar("T", bound="UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItem")



@_attrs_define
class UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItem:
    """ 
        Attributes:
            field (UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItemField):
            code (str): `setting_not_supported` — the channel has no such setting. `value_not_supported` — it has the
                setting but not this value. `conflicting_settings` — `sameDayCutoff` and `advanceNotice` were both sent for
                Airbnb or Booking.com, where they are one setting (`advanceNotice` is applied). `not_sent` — Expedia: check-
                in/out and the cut-off are two Partner Central calls, and the check-in/out call before the cut-off failed, so
                the cut-off was not sent. `channel_not_supported` — this endpoint does not change that channel yet (`fix` names
                the one that does). `channel_not_connected` — the listing is not on that channel. `booking_push_failed` — saved
                for Booking.com but Booking.com did not take it. `expedia_pending` — Partner Central was still applying it when
                the answer was sent (`detail.jobId`). Otherwise the channel's own error code (for example
                `listing_not_api_connected`, `airbnb_rejected`). Example: setting_not_supported.
            message (str):
            fix (str):
     """

    field: UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItemField
    code: str
    message: str
    fix: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        field = self.field.value

        code = self.code

        message = self.message

        fix = self.fix


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "field": field,
            "code": code,
            "message": message,
            "fix": fix,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItemField(d.pop("field"))




        code = d.pop("code")

        message = d.pop("message")

        fix = d.pop("fix")

        update_listing_settings_response_422_error_channels_additional_property_rejected_item = cls(
            field=field,
            code=code,
            message=message,
            fix=fix,
        )


        update_listing_settings_response_422_error_channels_additional_property_rejected_item.additional_properties = d
        return update_listing_settings_response_422_error_channels_additional_property_rejected_item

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
