from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_airbnb_property_response_200_attributes_cancellation import GetAirbnbPropertyResponse200AttributesCancellation
  from ..models.get_airbnb_property_response_200_attributes_check_in import GetAirbnbPropertyResponse200AttributesCheckIn
  from ..models.get_airbnb_property_response_200_attributes_check_out import GetAirbnbPropertyResponse200AttributesCheckOut
  from ..models.get_airbnb_property_response_200_attributes_house_rules import GetAirbnbPropertyResponse200AttributesHouseRules
  from ..models.get_airbnb_property_response_200_attributes_instant_book import GetAirbnbPropertyResponse200AttributesInstantBook
  from ..models.get_airbnb_property_response_200_attributes_location import GetAirbnbPropertyResponse200AttributesLocation





T = TypeVar("T", bound="GetAirbnbPropertyResponse200Attributes")



@_attrs_define
class GetAirbnbPropertyResponse200Attributes:
    """ The settings every room of the property shares.

        Attributes:
            check_in (GetAirbnbPropertyResponse200AttributesCheckIn | Unset):
            check_out (GetAirbnbPropertyResponse200AttributesCheckOut | Unset):
            instant_book (GetAirbnbPropertyResponse200AttributesInstantBook | Unset):
            cancellation (GetAirbnbPropertyResponse200AttributesCancellation | Unset):
            house_rules (GetAirbnbPropertyResponse200AttributesHouseRules | Unset):
            location (GetAirbnbPropertyResponse200AttributesLocation | Unset):
     """

    check_in: GetAirbnbPropertyResponse200AttributesCheckIn | Unset = UNSET
    check_out: GetAirbnbPropertyResponse200AttributesCheckOut | Unset = UNSET
    instant_book: GetAirbnbPropertyResponse200AttributesInstantBook | Unset = UNSET
    cancellation: GetAirbnbPropertyResponse200AttributesCancellation | Unset = UNSET
    house_rules: GetAirbnbPropertyResponse200AttributesHouseRules | Unset = UNSET
    location: GetAirbnbPropertyResponse200AttributesLocation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_airbnb_property_response_200_attributes_cancellation import GetAirbnbPropertyResponse200AttributesCancellation
        from ..models.get_airbnb_property_response_200_attributes_check_in import GetAirbnbPropertyResponse200AttributesCheckIn
        from ..models.get_airbnb_property_response_200_attributes_check_out import GetAirbnbPropertyResponse200AttributesCheckOut
        from ..models.get_airbnb_property_response_200_attributes_house_rules import GetAirbnbPropertyResponse200AttributesHouseRules
        from ..models.get_airbnb_property_response_200_attributes_instant_book import GetAirbnbPropertyResponse200AttributesInstantBook
        from ..models.get_airbnb_property_response_200_attributes_location import GetAirbnbPropertyResponse200AttributesLocation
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
        from ..models.get_airbnb_property_response_200_attributes_cancellation import GetAirbnbPropertyResponse200AttributesCancellation
        from ..models.get_airbnb_property_response_200_attributes_check_in import GetAirbnbPropertyResponse200AttributesCheckIn
        from ..models.get_airbnb_property_response_200_attributes_check_out import GetAirbnbPropertyResponse200AttributesCheckOut
        from ..models.get_airbnb_property_response_200_attributes_house_rules import GetAirbnbPropertyResponse200AttributesHouseRules
        from ..models.get_airbnb_property_response_200_attributes_instant_book import GetAirbnbPropertyResponse200AttributesInstantBook
        from ..models.get_airbnb_property_response_200_attributes_location import GetAirbnbPropertyResponse200AttributesLocation
        d = dict(src_dict)
        _check_in = d.pop("checkIn", UNSET)
        check_in: GetAirbnbPropertyResponse200AttributesCheckIn | Unset
        if isinstance(_check_in,  Unset):
            check_in = UNSET
        else:
            check_in = GetAirbnbPropertyResponse200AttributesCheckIn.from_dict(_check_in)




        _check_out = d.pop("checkOut", UNSET)
        check_out: GetAirbnbPropertyResponse200AttributesCheckOut | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = GetAirbnbPropertyResponse200AttributesCheckOut.from_dict(_check_out)




        _instant_book = d.pop("instantBook", UNSET)
        instant_book: GetAirbnbPropertyResponse200AttributesInstantBook | Unset
        if isinstance(_instant_book,  Unset):
            instant_book = UNSET
        else:
            instant_book = GetAirbnbPropertyResponse200AttributesInstantBook.from_dict(_instant_book)




        _cancellation = d.pop("cancellation", UNSET)
        cancellation: GetAirbnbPropertyResponse200AttributesCancellation | Unset
        if isinstance(_cancellation,  Unset):
            cancellation = UNSET
        else:
            cancellation = GetAirbnbPropertyResponse200AttributesCancellation.from_dict(_cancellation)




        _house_rules = d.pop("houseRules", UNSET)
        house_rules: GetAirbnbPropertyResponse200AttributesHouseRules | Unset
        if isinstance(_house_rules,  Unset):
            house_rules = UNSET
        else:
            house_rules = GetAirbnbPropertyResponse200AttributesHouseRules.from_dict(_house_rules)




        _location = d.pop("location", UNSET)
        location: GetAirbnbPropertyResponse200AttributesLocation | Unset
        if isinstance(_location,  Unset):
            location = UNSET
        else:
            location = GetAirbnbPropertyResponse200AttributesLocation.from_dict(_location)




        get_airbnb_property_response_200_attributes = cls(
            check_in=check_in,
            check_out=check_out,
            instant_book=instant_book,
            cancellation=cancellation,
            house_rules=house_rules,
            location=location,
        )


        get_airbnb_property_response_200_attributes.additional_properties = d
        return get_airbnb_property_response_200_attributes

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
