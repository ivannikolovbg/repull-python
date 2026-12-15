from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_property_body_cancellation import UpdateAirbnbPropertyBodyCancellation
  from ..models.update_airbnb_property_body_check_in import UpdateAirbnbPropertyBodyCheckIn
  from ..models.update_airbnb_property_body_check_out import UpdateAirbnbPropertyBodyCheckOut
  from ..models.update_airbnb_property_body_descriptions import UpdateAirbnbPropertyBodyDescriptions
  from ..models.update_airbnb_property_body_house_rules import UpdateAirbnbPropertyBodyHouseRules
  from ..models.update_airbnb_property_body_instant_book import UpdateAirbnbPropertyBodyInstantBook
  from ..models.update_airbnb_property_body_location import UpdateAirbnbPropertyBodyLocation
  from ..models.update_airbnb_property_body_spaces_item import UpdateAirbnbPropertyBodySpacesItem





T = TypeVar("T", bound="UpdateAirbnbPropertyBody")



@_attrs_define
class UpdateAirbnbPropertyBody:
    """ 
        Attributes:
            name (str | Unset):
            check_in (UpdateAirbnbPropertyBodyCheckIn | Unset):
            check_out (UpdateAirbnbPropertyBodyCheckOut | Unset):
            instant_book (UpdateAirbnbPropertyBodyInstantBook | Unset):
            cancellation (UpdateAirbnbPropertyBodyCancellation | Unset):
            house_rules (UpdateAirbnbPropertyBodyHouseRules | Unset):
            location (UpdateAirbnbPropertyBodyLocation | Unset):
            descriptions (UpdateAirbnbPropertyBodyDescriptions | Unset): The property's shared texts (one copy, not per
                language). A room's own name, summary, space, access, interaction and notes override them for that room.
            spaces (list[UpdateAirbnbPropertyBodySpacesItem] | Unset): The whole list of shared spaces as it should be
                afterwards. Keep a space by sending its `spaceId`.
     """

    name: str | Unset = UNSET
    check_in: UpdateAirbnbPropertyBodyCheckIn | Unset = UNSET
    check_out: UpdateAirbnbPropertyBodyCheckOut | Unset = UNSET
    instant_book: UpdateAirbnbPropertyBodyInstantBook | Unset = UNSET
    cancellation: UpdateAirbnbPropertyBodyCancellation | Unset = UNSET
    house_rules: UpdateAirbnbPropertyBodyHouseRules | Unset = UNSET
    location: UpdateAirbnbPropertyBodyLocation | Unset = UNSET
    descriptions: UpdateAirbnbPropertyBodyDescriptions | Unset = UNSET
    spaces: list[UpdateAirbnbPropertyBodySpacesItem] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_property_body_cancellation import UpdateAirbnbPropertyBodyCancellation
        from ..models.update_airbnb_property_body_check_in import UpdateAirbnbPropertyBodyCheckIn
        from ..models.update_airbnb_property_body_check_out import UpdateAirbnbPropertyBodyCheckOut
        from ..models.update_airbnb_property_body_descriptions import UpdateAirbnbPropertyBodyDescriptions
        from ..models.update_airbnb_property_body_house_rules import UpdateAirbnbPropertyBodyHouseRules
        from ..models.update_airbnb_property_body_instant_book import UpdateAirbnbPropertyBodyInstantBook
        from ..models.update_airbnb_property_body_location import UpdateAirbnbPropertyBodyLocation
        from ..models.update_airbnb_property_body_spaces_item import UpdateAirbnbPropertyBodySpacesItem
        name = self.name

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

        descriptions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.descriptions, Unset):
            descriptions = self.descriptions.to_dict()

        spaces: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.spaces, Unset):
            spaces = []
            for spaces_item_data in self.spaces:
                spaces_item = spaces_item_data.to_dict()
                spaces.append(spaces_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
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
        if descriptions is not UNSET:
            field_dict["descriptions"] = descriptions
        if spaces is not UNSET:
            field_dict["spaces"] = spaces

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_property_body_cancellation import UpdateAirbnbPropertyBodyCancellation
        from ..models.update_airbnb_property_body_check_in import UpdateAirbnbPropertyBodyCheckIn
        from ..models.update_airbnb_property_body_check_out import UpdateAirbnbPropertyBodyCheckOut
        from ..models.update_airbnb_property_body_descriptions import UpdateAirbnbPropertyBodyDescriptions
        from ..models.update_airbnb_property_body_house_rules import UpdateAirbnbPropertyBodyHouseRules
        from ..models.update_airbnb_property_body_instant_book import UpdateAirbnbPropertyBodyInstantBook
        from ..models.update_airbnb_property_body_location import UpdateAirbnbPropertyBodyLocation
        from ..models.update_airbnb_property_body_spaces_item import UpdateAirbnbPropertyBodySpacesItem
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _check_in = d.pop("checkIn", UNSET)
        check_in: UpdateAirbnbPropertyBodyCheckIn | Unset
        if isinstance(_check_in,  Unset):
            check_in = UNSET
        else:
            check_in = UpdateAirbnbPropertyBodyCheckIn.from_dict(_check_in)




        _check_out = d.pop("checkOut", UNSET)
        check_out: UpdateAirbnbPropertyBodyCheckOut | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = UpdateAirbnbPropertyBodyCheckOut.from_dict(_check_out)




        _instant_book = d.pop("instantBook", UNSET)
        instant_book: UpdateAirbnbPropertyBodyInstantBook | Unset
        if isinstance(_instant_book,  Unset):
            instant_book = UNSET
        else:
            instant_book = UpdateAirbnbPropertyBodyInstantBook.from_dict(_instant_book)




        _cancellation = d.pop("cancellation", UNSET)
        cancellation: UpdateAirbnbPropertyBodyCancellation | Unset
        if isinstance(_cancellation,  Unset):
            cancellation = UNSET
        else:
            cancellation = UpdateAirbnbPropertyBodyCancellation.from_dict(_cancellation)




        _house_rules = d.pop("houseRules", UNSET)
        house_rules: UpdateAirbnbPropertyBodyHouseRules | Unset
        if isinstance(_house_rules,  Unset):
            house_rules = UNSET
        else:
            house_rules = UpdateAirbnbPropertyBodyHouseRules.from_dict(_house_rules)




        _location = d.pop("location", UNSET)
        location: UpdateAirbnbPropertyBodyLocation | Unset
        if isinstance(_location,  Unset):
            location = UNSET
        else:
            location = UpdateAirbnbPropertyBodyLocation.from_dict(_location)




        _descriptions = d.pop("descriptions", UNSET)
        descriptions: UpdateAirbnbPropertyBodyDescriptions | Unset
        if isinstance(_descriptions,  Unset):
            descriptions = UNSET
        else:
            descriptions = UpdateAirbnbPropertyBodyDescriptions.from_dict(_descriptions)




        _spaces = d.pop("spaces", UNSET)
        spaces: list[UpdateAirbnbPropertyBodySpacesItem] | Unset = UNSET
        if _spaces is not UNSET:
            spaces = []
            for spaces_item_data in _spaces:
                spaces_item = UpdateAirbnbPropertyBodySpacesItem.from_dict(spaces_item_data)



                spaces.append(spaces_item)


        update_airbnb_property_body = cls(
            name=name,
            check_in=check_in,
            check_out=check_out,
            instant_book=instant_book,
            cancellation=cancellation,
            house_rules=house_rules,
            location=location,
            descriptions=descriptions,
            spaces=spaces,
        )

        return update_airbnb_property_body

