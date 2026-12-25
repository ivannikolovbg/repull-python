from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_response_200_settings_type_0_channels_booking_preparation_time_source import UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeSource
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_response_200_settings_type_0_channels_booking_preparation_time_value_type_0 import UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeValueType0





T = TypeVar("T", bound="UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTime")



@_attrs_define
class UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTime:
    """ 
        Attributes:
            supported (bool): Whether this endpoint can change this setting on this channel.
            value (None | UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeValueType0):
            source (UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeSource): `listing` — the
                channel holds the listing's own value (`settings`). `channel` — a value set for this channel only.
                `channel_default` — Repull holds no value; the channel keeps its own (for example what was set in the
                Booking.com Extranet). `null` when not supported.
            reason (str | Unset): Present when `supported` is false: why.
            fix (str | Unset): Present when `supported` is false: where to change it instead.
     """

    supported: bool
    value: None | UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeValueType0
    source: UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeSource
    reason: str | Unset = UNSET
    fix: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_response_200_settings_type_0_channels_booking_preparation_time_value_type_0 import UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeValueType0
        supported = self.supported

        value: dict[str, Any] | None
        if isinstance(self.value, UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeValueType0):
            value = self.value.to_dict()
        else:
            value = self.value

        source = self.source.value

        reason = self.reason

        fix = self.fix


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "supported": supported,
            "value": value,
            "source": source,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if fix is not UNSET:
            field_dict["fix"] = fix

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_response_200_settings_type_0_channels_booking_preparation_time_value_type_0 import UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeValueType0
        d = dict(src_dict)
        supported = d.pop("supported")

        def _parse_value(data: object) -> None | UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeValueType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_0 = UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeValueType0.from_dict(data)



                return value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeValueType0, data)

        value = _parse_value(d.pop("value"))


        source = UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeSource(d.pop("source"))




        reason = d.pop("reason", UNSET)

        fix = d.pop("fix", UNSET)

        update_listing_settings_response_200_settings_type_0_channels_booking_preparation_time = cls(
            supported=supported,
            value=value,
            source=source,
            reason=reason,
            fix=fix,
        )


        update_listing_settings_response_200_settings_type_0_channels_booking_preparation_time.additional_properties = d
        return update_listing_settings_response_200_settings_type_0_channels_booking_preparation_time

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
