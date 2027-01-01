from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_property_body_instant_book_guest_category import UpdateAirbnbPropertyBodyInstantBookGuestCategory
from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateAirbnbPropertyBodyInstantBook")



@_attrs_define
class UpdateAirbnbPropertyBodyInstantBook:
    """ 
        Attributes:
            enabled (bool | Unset):
            guest_category (UpdateAirbnbPropertyBodyInstantBookGuestCategory | Unset): Airbnb's values: `everyone`,
                `well_reviewed_guests`, `off`. `experienced_guests_only` and `recommended_guests_only` are older names for
                `well_reviewed_guests`.
            requires_good_track_record (bool | Unset):
     """

    enabled: bool | Unset = UNSET
    guest_category: UpdateAirbnbPropertyBodyInstantBookGuestCategory | Unset = UNSET
    requires_good_track_record: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        guest_category: str | Unset = UNSET
        if not isinstance(self.guest_category, Unset):
            guest_category = self.guest_category.value


        requires_good_track_record = self.requires_good_track_record


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if guest_category is not UNSET:
            field_dict["guestCategory"] = guest_category
        if requires_good_track_record is not UNSET:
            field_dict["requiresGoodTrackRecord"] = requires_good_track_record

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        _guest_category = d.pop("guestCategory", UNSET)
        guest_category: UpdateAirbnbPropertyBodyInstantBookGuestCategory | Unset
        if isinstance(_guest_category,  Unset):
            guest_category = UNSET
        else:
            guest_category = UpdateAirbnbPropertyBodyInstantBookGuestCategory(_guest_category)




        requires_good_track_record = d.pop("requiresGoodTrackRecord", UNSET)

        update_airbnb_property_body_instant_book = cls(
            enabled=enabled,
            guest_category=guest_category,
            requires_good_track_record=requires_good_track_record,
        )


        update_airbnb_property_body_instant_book.additional_properties = d
        return update_airbnb_property_body_instant_book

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
