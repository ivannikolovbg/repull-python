from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_response_200_channels_expedia_applied_item import UpdateListingSettingsResponse200ChannelsExpediaAppliedItem
from ..models.update_listing_settings_response_200_channels_expedia_status import UpdateListingSettingsResponse200ChannelsExpediaStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_response_200_channels_expedia_detail import UpdateListingSettingsResponse200ChannelsExpediaDetail
  from ..models.update_listing_settings_response_200_channels_expedia_rejected_item import UpdateListingSettingsResponse200ChannelsExpediaRejectedItem
  from ..models.update_listing_settings_response_200_channels_expedia_sent import UpdateListingSettingsResponse200ChannelsExpediaSent





T = TypeVar("T", bound="UpdateListingSettingsResponse200ChannelsExpedia")



@_attrs_define
class UpdateListingSettingsResponse200ChannelsExpedia:
    """ 
        Attributes:
            status (UpdateListingSettingsResponse200ChannelsExpediaStatus):
            applied (list[UpdateListingSettingsResponse200ChannelsExpediaAppliedItem]): Settings the channel now holds.
            rejected (list[UpdateListingSettingsResponse200ChannelsExpediaRejectedItem]): Settings the channel did not take,
                each with the reason and the fix. Never dropped silently.
            sent (UpdateListingSettingsResponse200ChannelsExpediaSent): What this channel was sent: the top-level values
                with this channel's overrides on top.
            detail (UpdateListingSettingsResponse200ChannelsExpediaDetail | Unset): Booking.com: `targets` — each
                Booking.com property and room the window was written to, with `pushed` and Booking.com's `reason` when refused —
                and the values sent (`minAdvanceRes`, `maxAdvanceRes`, e.g. `24H`, `360D`). Airbnb: `groups` written
                (`bookingSettings`, `availabilityRules`, `propertyAttributes`). Expedia: `propertyId`, `roomTypeId`,
                `propertyWide: true` and `unitListingIds` (every listing that shares the times), and the Partner Central
                `jobId`.
     """

    status: UpdateListingSettingsResponse200ChannelsExpediaStatus
    applied: list[UpdateListingSettingsResponse200ChannelsExpediaAppliedItem]
    rejected: list[UpdateListingSettingsResponse200ChannelsExpediaRejectedItem]
    sent: UpdateListingSettingsResponse200ChannelsExpediaSent
    detail: UpdateListingSettingsResponse200ChannelsExpediaDetail | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_response_200_channels_expedia_detail import UpdateListingSettingsResponse200ChannelsExpediaDetail
        from ..models.update_listing_settings_response_200_channels_expedia_rejected_item import UpdateListingSettingsResponse200ChannelsExpediaRejectedItem
        from ..models.update_listing_settings_response_200_channels_expedia_sent import UpdateListingSettingsResponse200ChannelsExpediaSent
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
        from ..models.update_listing_settings_response_200_channels_expedia_detail import UpdateListingSettingsResponse200ChannelsExpediaDetail
        from ..models.update_listing_settings_response_200_channels_expedia_rejected_item import UpdateListingSettingsResponse200ChannelsExpediaRejectedItem
        from ..models.update_listing_settings_response_200_channels_expedia_sent import UpdateListingSettingsResponse200ChannelsExpediaSent
        d = dict(src_dict)
        status = UpdateListingSettingsResponse200ChannelsExpediaStatus(d.pop("status"))




        applied = []
        _applied = d.pop("applied")
        for applied_item_data in (_applied):
            applied_item = UpdateListingSettingsResponse200ChannelsExpediaAppliedItem(applied_item_data)



            applied.append(applied_item)


        rejected = []
        _rejected = d.pop("rejected")
        for rejected_item_data in (_rejected):
            rejected_item = UpdateListingSettingsResponse200ChannelsExpediaRejectedItem.from_dict(rejected_item_data)



            rejected.append(rejected_item)


        sent = UpdateListingSettingsResponse200ChannelsExpediaSent.from_dict(d.pop("sent"))




        _detail = d.pop("detail", UNSET)
        detail: UpdateListingSettingsResponse200ChannelsExpediaDetail | Unset
        if isinstance(_detail,  Unset):
            detail = UNSET
        else:
            detail = UpdateListingSettingsResponse200ChannelsExpediaDetail.from_dict(_detail)




        update_listing_settings_response_200_channels_expedia = cls(
            status=status,
            applied=applied,
            rejected=rejected,
            sent=sent,
            detail=detail,
        )


        update_listing_settings_response_200_channels_expedia.additional_properties = d
        return update_listing_settings_response_200_channels_expedia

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
