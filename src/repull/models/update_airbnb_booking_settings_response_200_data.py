from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_booking_settings_response_200_data_applied_item import UpdateAirbnbBookingSettingsResponse200DataAppliedItem
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_booking_settings_response_200_data_applied_to import UpdateAirbnbBookingSettingsResponse200DataAppliedTo
  from ..models.update_airbnb_booking_settings_response_200_data_settings import UpdateAirbnbBookingSettingsResponse200DataSettings





T = TypeVar("T", bound="UpdateAirbnbBookingSettingsResponse200Data")



@_attrs_define
class UpdateAirbnbBookingSettingsResponse200Data:
    """ 
        Attributes:
            applied (list[UpdateAirbnbBookingSettingsResponse200DataAppliedItem]): Which upstream groups this request wrote.
                `propertyAttributes` is the Airbnb property of a grouped listing.
            settings (UpdateAirbnbBookingSettingsResponse200DataSettings):
            applied_to (UpdateAirbnbBookingSettingsResponse200DataAppliedTo | Unset): Which of the fields you sent were
                written to the Airbnb **property** — they now apply to **every room** of the property — and which to this
                listing only. `property` is always `[]` for a listing that is not grouped into a property. Field names are the
                request's own.
            airbnb_property_id (None | str | Unset): The Airbnb property this listing is grouped into (B&B and serviced-
                apartment listings sharing a host and an address), else `null`. For a grouped listing the property owns check-
                in/out, Instant Book and the cancellation policy, and they are the same for every room. Example: 900001.
     """

    applied: list[UpdateAirbnbBookingSettingsResponse200DataAppliedItem]
    settings: UpdateAirbnbBookingSettingsResponse200DataSettings
    applied_to: UpdateAirbnbBookingSettingsResponse200DataAppliedTo | Unset = UNSET
    airbnb_property_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_booking_settings_response_200_data_applied_to import UpdateAirbnbBookingSettingsResponse200DataAppliedTo
        from ..models.update_airbnb_booking_settings_response_200_data_settings import UpdateAirbnbBookingSettingsResponse200DataSettings
        applied = []
        for applied_item_data in self.applied:
            applied_item = applied_item_data.value
            applied.append(applied_item)



        settings = self.settings.to_dict()

        applied_to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.applied_to, Unset):
            applied_to = self.applied_to.to_dict()

        airbnb_property_id: None | str | Unset
        if isinstance(self.airbnb_property_id, Unset):
            airbnb_property_id = UNSET
        else:
            airbnb_property_id = self.airbnb_property_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "applied": applied,
            "settings": settings,
        })
        if applied_to is not UNSET:
            field_dict["appliedTo"] = applied_to
        if airbnb_property_id is not UNSET:
            field_dict["airbnbPropertyId"] = airbnb_property_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_booking_settings_response_200_data_applied_to import UpdateAirbnbBookingSettingsResponse200DataAppliedTo
        from ..models.update_airbnb_booking_settings_response_200_data_settings import UpdateAirbnbBookingSettingsResponse200DataSettings
        d = dict(src_dict)
        applied = []
        _applied = d.pop("applied")
        for applied_item_data in (_applied):
            applied_item = UpdateAirbnbBookingSettingsResponse200DataAppliedItem(applied_item_data)



            applied.append(applied_item)


        settings = UpdateAirbnbBookingSettingsResponse200DataSettings.from_dict(d.pop("settings"))




        _applied_to = d.pop("appliedTo", UNSET)
        applied_to: UpdateAirbnbBookingSettingsResponse200DataAppliedTo | Unset
        if isinstance(_applied_to,  Unset):
            applied_to = UNSET
        else:
            applied_to = UpdateAirbnbBookingSettingsResponse200DataAppliedTo.from_dict(_applied_to)




        def _parse_airbnb_property_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        airbnb_property_id = _parse_airbnb_property_id(d.pop("airbnbPropertyId", UNSET))


        update_airbnb_booking_settings_response_200_data = cls(
            applied=applied,
            settings=settings,
            applied_to=applied_to,
            airbnb_property_id=airbnb_property_id,
        )


        update_airbnb_booking_settings_response_200_data.additional_properties = d
        return update_airbnb_booking_settings_response_200_data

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
