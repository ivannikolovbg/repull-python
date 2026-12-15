from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_property_response_200_property_type_0_attributes_cancellation import UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellation
  from ..models.update_airbnb_property_response_200_property_type_0_attributes_check_in import UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckIn
  from ..models.update_airbnb_property_response_200_property_type_0_attributes_check_out import UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOut
  from ..models.update_airbnb_property_response_200_property_type_0_attributes_house_rules import UpdateAirbnbPropertyResponse200PropertyType0AttributesHouseRules
  from ..models.update_airbnb_property_response_200_property_type_0_attributes_instant_book import UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBook
  from ..models.update_airbnb_property_response_200_property_type_0_attributes_location import UpdateAirbnbPropertyResponse200PropertyType0AttributesLocation





T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200PropertyType0Attributes")



@_attrs_define
class UpdateAirbnbPropertyResponse200PropertyType0Attributes:
    """ The settings every room of the property shares.

        Attributes:
            check_in (UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckIn | Unset):
            check_out (UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOut | Unset):
            instant_book (UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBook | Unset):
            cancellation (UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellation | Unset):
            house_rules (UpdateAirbnbPropertyResponse200PropertyType0AttributesHouseRules | Unset):
            location (UpdateAirbnbPropertyResponse200PropertyType0AttributesLocation | Unset):
     """

    check_in: UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckIn | Unset = UNSET
    check_out: UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOut | Unset = UNSET
    instant_book: UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBook | Unset = UNSET
    cancellation: UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellation | Unset = UNSET
    house_rules: UpdateAirbnbPropertyResponse200PropertyType0AttributesHouseRules | Unset = UNSET
    location: UpdateAirbnbPropertyResponse200PropertyType0AttributesLocation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_cancellation import UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellation
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_check_in import UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckIn
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_check_out import UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOut
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_house_rules import UpdateAirbnbPropertyResponse200PropertyType0AttributesHouseRules
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_instant_book import UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBook
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_location import UpdateAirbnbPropertyResponse200PropertyType0AttributesLocation
        check_in: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_in, Unset):
            check_in = self.check_in.to_dict()

        check_out: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_out, Unset):
            check_out = self.check_out.to_dict()

        instant_book: dict[str, Any] | Unset = UNSET
        if not isinstance(self.instant_book, Unset):
            instant_book = self.instant_book.to_dict()

        cancellation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cancellation, Unset):
            cancellation = self.cancellation.to_dict()

        house_rules: dict[str, Any] | Unset = UNSET
        if not isinstance(self.house_rules, Unset):
            house_rules = self.house_rules.to_dict()

        location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.location, Unset):
            location = self.location.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if check_in is not UNSET:
            field_dict["checkIn"] = check_in
        if check_out is not UNSET:
            field_dict["checkOut"] = check_out
        if instant_book is not UNSET:
            field_dict["instantBook"] = instant_book
        if cancellation is not UNSET:
            field_dict["cancellation"] = cancellation
        if house_rules is not UNSET:
            field_dict["houseRules"] = house_rules
        if location is not UNSET:
            field_dict["location"] = location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_cancellation import UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellation
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_check_in import UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckIn
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_check_out import UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOut
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_house_rules import UpdateAirbnbPropertyResponse200PropertyType0AttributesHouseRules
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_instant_book import UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBook
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_location import UpdateAirbnbPropertyResponse200PropertyType0AttributesLocation
        d = dict(src_dict)
        _check_in = d.pop("checkIn", UNSET)
        check_in: UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckIn | Unset
        if isinstance(_check_in,  Unset):
            check_in = UNSET
        else:
            check_in = UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckIn.from_dict(_check_in)




        _check_out = d.pop("checkOut", UNSET)
        check_out: UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOut | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = UpdateAirbnbPropertyResponse200PropertyType0AttributesCheckOut.from_dict(_check_out)




        _instant_book = d.pop("instantBook", UNSET)
        instant_book: UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBook | Unset
        if isinstance(_instant_book,  Unset):
            instant_book = UNSET
        else:
            instant_book = UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBook.from_dict(_instant_book)




        _cancellation = d.pop("cancellation", UNSET)
        cancellation: UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellation | Unset
        if isinstance(_cancellation,  Unset):
            cancellation = UNSET
        else:
            cancellation = UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellation.from_dict(_cancellation)




        _house_rules = d.pop("houseRules", UNSET)
        house_rules: UpdateAirbnbPropertyResponse200PropertyType0AttributesHouseRules | Unset
        if isinstance(_house_rules,  Unset):
            house_rules = UNSET
        else:
            house_rules = UpdateAirbnbPropertyResponse200PropertyType0AttributesHouseRules.from_dict(_house_rules)




        _location = d.pop("location", UNSET)
        location: UpdateAirbnbPropertyResponse200PropertyType0AttributesLocation | Unset
        if isinstance(_location,  Unset):
            location = UNSET
        else:
            location = UpdateAirbnbPropertyResponse200PropertyType0AttributesLocation.from_dict(_location)




        update_airbnb_property_response_200_property_type_0_attributes = cls(
            check_in=check_in,
            check_out=check_out,
            instant_book=instant_book,
            cancellation=cancellation,
            house_rules=house_rules,
            location=location,
        )


        update_airbnb_property_response_200_property_type_0_attributes.additional_properties = d
        return update_airbnb_property_response_200_property_type_0_attributes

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
