from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_listing_details_write_request_property_type_group import AirbnbListingDetailsWriteRequestPropertyTypeGroup
from ..models.airbnb_listing_details_write_request_room_type_category import AirbnbListingDetailsWriteRequestRoomTypeCategory
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_listing_details_write_request_check_in_option import AirbnbListingDetailsWriteRequestCheckInOption
  from ..models.airbnb_listing_details_write_request_quiet_hours_item import AirbnbListingDetailsWriteRequestQuietHoursItem





T = TypeVar("T", bound="AirbnbListingDetailsWriteRequest")



@_attrs_define
class AirbnbListingDetailsWriteRequest:
    """ Update what kind of property this is, how many guests it sleeps and its bedrooms, beds and bathrooms, when the quiet
    hours are, how the guest gets in, the house manual, directions, Wi-Fi details or the host-only listing nickname. At
    least one field required. These are among the attributes Airbnb locks on established listings — see `blockedFields`
    on the response.

        Attributes:
            property_type_group (AirbnbListingDetailsWriteRequestPropertyTypeGroup | Unset): The coarse building family.
            property_type_category (str | Unset): The specific type inside the group, e.g. `apartment`, `condominium`,
                `townhouse`, `guesthouse`. Airbnb validates it against the group, so send both when you are changing the kind of
                property.
            room_type_category (AirbnbListingDetailsWriteRequestRoomTypeCategory | Unset): What the guest gets of the
                property.
            quiet_hours (list[AirbnbListingDetailsWriteRequestQuietHoursItem] | Unset): Whole hours on a 24h clock, as
                strings.
            check_in_option (AirbnbListingDetailsWriteRequestCheckInOption | Unset): How the guest lets themselves in —
                Airbnb's `check_in_option`. `instruction` is the arrival instructions the guest sees.
            house_manual (None | str | Unset): The house manual guests see after booking.
            directions (None | str | Unset): Directions to the property, shown to booked guests.
            wifi_network (None | str | Unset): Wi-Fi network name.
            wifi_password (None | str | Unset): Wi-Fi password.
            person_capacity (int | Unset): The most guests the place sleeps. Read back as `personCapacity`. Example: 8.
            bedrooms (int | Unset): Number of bedrooms (0 for a studio). Read back as `bedrooms`. Example: 4.
            beds (int | Unset): Number of beds. Read back as `beds`. Example: 4.
            bathrooms (float | Unset): Number of bathrooms, in halves (1.5 = one full and one half bathroom). Read back as
                `bathrooms` (a string, e.g. `"2.5"`). Example: 2.5.
            listing_nickname (str | Unset): The listing's internal name in Airbnb — shown only to the host (in the listings
                list, calendar and reservations), never to guests. 1-40 characters; Airbnb refuses longer. Not the guest-facing
                title, which is `name` on `PUT …/descriptions`. Read it back as `listingNickname` on `GET …/details`. Example:
                Storgatan 12.
     """

    property_type_group: AirbnbListingDetailsWriteRequestPropertyTypeGroup | Unset = UNSET
    property_type_category: str | Unset = UNSET
    room_type_category: AirbnbListingDetailsWriteRequestRoomTypeCategory | Unset = UNSET
    quiet_hours: list[AirbnbListingDetailsWriteRequestQuietHoursItem] | Unset = UNSET
    check_in_option: AirbnbListingDetailsWriteRequestCheckInOption | Unset = UNSET
    house_manual: None | str | Unset = UNSET
    directions: None | str | Unset = UNSET
    wifi_network: None | str | Unset = UNSET
    wifi_password: None | str | Unset = UNSET
    person_capacity: int | Unset = UNSET
    bedrooms: int | Unset = UNSET
    beds: int | Unset = UNSET
    bathrooms: float | Unset = UNSET
    listing_nickname: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_listing_details_write_request_check_in_option import AirbnbListingDetailsWriteRequestCheckInOption
        from ..models.airbnb_listing_details_write_request_quiet_hours_item import AirbnbListingDetailsWriteRequestQuietHoursItem
        property_type_group: str | Unset = UNSET
        if not isinstance(self.property_type_group, Unset):
            property_type_group = self.property_type_group.value


        property_type_category = self.property_type_category

        room_type_category: str | Unset = UNSET
        if not isinstance(self.room_type_category, Unset):
            room_type_category = self.room_type_category.value


        quiet_hours: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quiet_hours, Unset):
            quiet_hours = []
            for quiet_hours_item_data in self.quiet_hours:
                quiet_hours_item = quiet_hours_item_data.to_dict()
                quiet_hours.append(quiet_hours_item)



        check_in_option: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_in_option, Unset):
            check_in_option = self.check_in_option.to_dict()

        house_manual: None | str | Unset
        if isinstance(self.house_manual, Unset):
            house_manual = UNSET
        else:
            house_manual = self.house_manual

        directions: None | str | Unset
        if isinstance(self.directions, Unset):
            directions = UNSET
        else:
            directions = self.directions

        wifi_network: None | str | Unset
        if isinstance(self.wifi_network, Unset):
            wifi_network = UNSET
        else:
            wifi_network = self.wifi_network

        wifi_password: None | str | Unset
        if isinstance(self.wifi_password, Unset):
            wifi_password = UNSET
        else:
            wifi_password = self.wifi_password

        person_capacity = self.person_capacity

        bedrooms = self.bedrooms

        beds = self.beds

        bathrooms = self.bathrooms

        listing_nickname = self.listing_nickname


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if property_type_group is not UNSET:
            field_dict["property_type_group"] = property_type_group
        if property_type_category is not UNSET:
            field_dict["property_type_category"] = property_type_category
        if room_type_category is not UNSET:
            field_dict["room_type_category"] = room_type_category
        if quiet_hours is not UNSET:
            field_dict["quiet_hours"] = quiet_hours
        if check_in_option is not UNSET:
            field_dict["check_in_option"] = check_in_option
        if house_manual is not UNSET:
            field_dict["house_manual"] = house_manual
        if directions is not UNSET:
            field_dict["directions"] = directions
        if wifi_network is not UNSET:
            field_dict["wifi_network"] = wifi_network
        if wifi_password is not UNSET:
            field_dict["wifi_password"] = wifi_password
        if person_capacity is not UNSET:
            field_dict["person_capacity"] = person_capacity
        if bedrooms is not UNSET:
            field_dict["bedrooms"] = bedrooms
        if beds is not UNSET:
            field_dict["beds"] = beds
        if bathrooms is not UNSET:
            field_dict["bathrooms"] = bathrooms
        if listing_nickname is not UNSET:
            field_dict["listing_nickname"] = listing_nickname

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_listing_details_write_request_check_in_option import AirbnbListingDetailsWriteRequestCheckInOption
        from ..models.airbnb_listing_details_write_request_quiet_hours_item import AirbnbListingDetailsWriteRequestQuietHoursItem
        d = dict(src_dict)
        _property_type_group = d.pop("property_type_group", UNSET)
        property_type_group: AirbnbListingDetailsWriteRequestPropertyTypeGroup | Unset
        if isinstance(_property_type_group,  Unset):
            property_type_group = UNSET
        else:
            property_type_group = AirbnbListingDetailsWriteRequestPropertyTypeGroup(_property_type_group)




        property_type_category = d.pop("property_type_category", UNSET)

        _room_type_category = d.pop("room_type_category", UNSET)
        room_type_category: AirbnbListingDetailsWriteRequestRoomTypeCategory | Unset
        if isinstance(_room_type_category,  Unset):
            room_type_category = UNSET
        else:
            room_type_category = AirbnbListingDetailsWriteRequestRoomTypeCategory(_room_type_category)




        _quiet_hours = d.pop("quiet_hours", UNSET)
        quiet_hours: list[AirbnbListingDetailsWriteRequestQuietHoursItem] | Unset = UNSET
        if _quiet_hours is not UNSET:
            quiet_hours = []
            for quiet_hours_item_data in _quiet_hours:
                quiet_hours_item = AirbnbListingDetailsWriteRequestQuietHoursItem.from_dict(quiet_hours_item_data)



                quiet_hours.append(quiet_hours_item)


        _check_in_option = d.pop("check_in_option", UNSET)
        check_in_option: AirbnbListingDetailsWriteRequestCheckInOption | Unset
        if isinstance(_check_in_option,  Unset):
            check_in_option = UNSET
        else:
            check_in_option = AirbnbListingDetailsWriteRequestCheckInOption.from_dict(_check_in_option)




        def _parse_house_manual(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        house_manual = _parse_house_manual(d.pop("house_manual", UNSET))


        def _parse_directions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        directions = _parse_directions(d.pop("directions", UNSET))


        def _parse_wifi_network(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wifi_network = _parse_wifi_network(d.pop("wifi_network", UNSET))


        def _parse_wifi_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wifi_password = _parse_wifi_password(d.pop("wifi_password", UNSET))


        person_capacity = d.pop("person_capacity", UNSET)

        bedrooms = d.pop("bedrooms", UNSET)

        beds = d.pop("beds", UNSET)

        bathrooms = d.pop("bathrooms", UNSET)

        listing_nickname = d.pop("listing_nickname", UNSET)

        airbnb_listing_details_write_request = cls(
            property_type_group=property_type_group,
            property_type_category=property_type_category,
            room_type_category=room_type_category,
            quiet_hours=quiet_hours,
            check_in_option=check_in_option,
            house_manual=house_manual,
            directions=directions,
            wifi_network=wifi_network,
            wifi_password=wifi_password,
            person_capacity=person_capacity,
            bedrooms=bedrooms,
            beds=beds,
            bathrooms=bathrooms,
            listing_nickname=listing_nickname,
        )

        return airbnb_listing_details_write_request

