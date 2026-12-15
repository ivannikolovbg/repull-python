from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_property_response_200_property_type_0_attributes_instant_book_guest_category_type_1 import UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType1
from ..models.update_airbnb_property_response_200_property_type_0_attributes_instant_book_guest_category_type_2_type_1 import UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType2Type1
from ..models.update_airbnb_property_response_200_property_type_0_attributes_instant_book_guest_category_type_3_type_1 import UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBook")



@_attrs_define
class UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBook:
    """ 
        Attributes:
            enabled (bool | None | Unset):
            guest_category (None | Unset |
                UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType1 |
                UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType2Type1 |
                UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType3Type1):
     """

    enabled: bool | None | Unset = UNSET
    guest_category: None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType2Type1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType3Type1 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        guest_category: None | str | Unset
        if isinstance(self.guest_category, Unset):
            guest_category = UNSET
        elif isinstance(self.guest_category, UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType1):
            guest_category = self.guest_category.value
        elif isinstance(self.guest_category, UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType2Type1):
            guest_category = self.guest_category.value
        elif isinstance(self.guest_category, UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType3Type1):
            guest_category = self.guest_category.value
        else:
            guest_category = self.guest_category


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if guest_category is not UNSET:
            field_dict["guestCategory"] = guest_category

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enabled = _parse_enabled(d.pop("enabled", UNSET))


        def _parse_guest_category(data: object) -> None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType2Type1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                guest_category_type_1 = UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType1(data)



                return guest_category_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                guest_category_type_2_type_1 = UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType2Type1(data)



                return guest_category_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                guest_category_type_3_type_1 = UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType3Type1(data)



                return guest_category_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType2Type1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType3Type1, data)

        guest_category = _parse_guest_category(d.pop("guestCategory", UNSET))


        update_airbnb_property_response_200_property_type_0_attributes_instant_book = cls(
            enabled=enabled,
            guest_category=guest_category,
        )


        update_airbnb_property_response_200_property_type_0_attributes_instant_book.additional_properties = d
        return update_airbnb_property_response_200_property_type_0_attributes_instant_book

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
