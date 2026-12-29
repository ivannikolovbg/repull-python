from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_response_422_error_channels_additional_property_applied_item import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyAppliedItem
from ..models.update_listing_settings_response_422_error_channels_additional_property_status import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_response_422_error_channels_additional_property_detail import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyDetail
  from ..models.update_listing_settings_response_422_error_channels_additional_property_rejected_item import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItem
  from ..models.update_listing_settings_response_422_error_channels_additional_property_sent import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertySent





T = TypeVar("T", bound="UpdateListingSettingsResponse422ErrorChannelsAdditionalProperty")



@_attrs_define
class UpdateListingSettingsResponse422ErrorChannelsAdditionalProperty:
    """ 
        Attributes:
            status (UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyStatus):
            applied (list[UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyAppliedItem]): Settings the channel
                now holds.
            rejected (list[UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItem]): Settings the
                channel did not take, each with the reason and the fix. Never dropped silently.
            sent (UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertySent): What this channel was sent: the top-
                level values with this channel's overrides on top.
            detail (UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyDetail | Unset): Booking.com: `targets` —
                each Booking.com property and room the window was written to, with `pushed` and Booking.com's `reason` when
                refused — and the values sent (`minAdvanceRes`, `maxAdvanceRes`, e.g. `24H`, `360D`). Airbnb: `groups` written
                (`bookingSettings`, `availabilityRules`, `propertyAttributes`). Expedia: `propertyId`, `roomTypeId`,
                `propertyWide: true` and `unitListingIds` (every listing that shares the times), and the Partner Central
                `jobId`.
     """

    status: UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyStatus
    applied: list[UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyAppliedItem]
    rejected: list[UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItem]
    sent: UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertySent
    detail: UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyDetail | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_response_422_error_channels_additional_property_detail import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyDetail
        from ..models.update_listing_settings_response_422_error_channels_additional_property_rejected_item import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItem
        from ..models.update_listing_settings_response_422_error_channels_additional_property_sent import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertySent
        status = self.status.value

        applied = []
        for applied_item_data in self.applied:
            applied_item = applied_item_data.value
            applied.append(applied_item)



        rejected = []
        for rejected_item_data in self.rejected:
            rejected_item = rejected_item_data.to_dict()
            rejected.append(rejected_item)



        sent = self.sent.to_dict()

        detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.detail, Unset):
            detail = self.detail.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "applied": applied,
            "rejected": rejected,
            "sent": sent,
        })
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_response_422_error_channels_additional_property_detail import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyDetail
        from ..models.update_listing_settings_response_422_error_channels_additional_property_rejected_item import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItem
        from ..models.update_listing_settings_response_422_error_channels_additional_property_sent import UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertySent
        d = dict(src_dict)
        status = UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyStatus(d.pop("status"))




        applied = []
        _applied = d.pop("applied")
        for applied_item_data in (_applied):
            applied_item = UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyAppliedItem(applied_item_data)



            applied.append(applied_item)


        rejected = []
        _rejected = d.pop("rejected")
        for rejected_item_data in (_rejected):
            rejected_item = UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItem.from_dict(rejected_item_data)



            rejected.append(rejected_item)


        sent = UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertySent.from_dict(d.pop("sent"))




        _detail = d.pop("detail", UNSET)
        detail: UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyDetail | Unset
        if isinstance(_detail,  Unset):
            detail = UNSET
        else:
            detail = UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyDetail.from_dict(_detail)




        update_listing_settings_response_422_error_channels_additional_property = cls(
            status=status,
            applied=applied,
            rejected=rejected,
            sent=sent,
            detail=detail,
        )


        update_listing_settings_response_422_error_channels_additional_property.additional_properties = d
        return update_listing_settings_response_422_error_channels_additional_property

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
