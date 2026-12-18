from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_content_update_request_details_room_type_category import ListingContentUpdateRequestDetailsRoomTypeCategory
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.listing_content_update_request_details_property_size_type_0 import ListingContentUpdateRequestDetailsPropertySizeType0





T = TypeVar("T", bound="ListingContentUpdateRequestDetails")



@_attrs_define
class ListingContentUpdateRequestDetails:
    """ What KIND of property this is. The publish path reads all three on every push, so setting them here is the update
    path for a listing that already exists — `POST /v1/listings` could only set the type at creation. Airbnb may lock
    these on an established listing; the publish response reports that in `lockedFields`.

        Attributes:
            property_type (None | str | Unset): Free-form property type; mapped to Airbnb's property-type group at publish
                time. Example: apartment.
            property_type_category (None | str | Unset): Airbnb's `property_type_category`, e.g. `apartment`, `condominium`,
                `townhouse`.
            room_type_category (ListingContentUpdateRequestDetailsRoomTypeCategory | Unset): What the guest gets of the
                property.
            wifi_network (None | str | Unset): WiFi network name, sent to Airbnb with the listing details. Example: Casa-
                Guest.
            wifi_password (None | str | Unset): WiFi password, sent to Airbnb with the listing details. Example: sunny-
                loft-24.
            house_manual (None | str | Unset): House manual guests see after booking. Example: The boiler switch is in the
                hall cupboard..
            directions (None | str | Unset): Directions to the property guests see after booking. Example: Enter through the
                blue gate on Rua Nova..
            property_size (ListingContentUpdateRequestDetailsPropertySizeType0 | None | Unset): Floor area. `null` clears
                it.
            year_built (int | None | Unset): Year the building was built. Example: 1998.
            number_of_floors (int | None | Unset): Floors in the building. Example: 4.
            listing_floor (int | None | Unset): Floor the listing is on (0 = ground floor). Example: 2.
     """

    property_type: None | str | Unset = UNSET
    property_type_category: None | str | Unset = UNSET
    room_type_category: ListingContentUpdateRequestDetailsRoomTypeCategory | Unset = UNSET
    wifi_network: None | str | Unset = UNSET
    wifi_password: None | str | Unset = UNSET
    house_manual: None | str | Unset = UNSET
    directions: None | str | Unset = UNSET
    property_size: ListingContentUpdateRequestDetailsPropertySizeType0 | None | Unset = UNSET
    year_built: int | None | Unset = UNSET
    number_of_floors: int | None | Unset = UNSET
    listing_floor: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_content_update_request_details_property_size_type_0 import ListingContentUpdateRequestDetailsPropertySizeType0
        property_type: None | str | Unset
        if isinstance(self.property_type, Unset):
            property_type = UNSET
        else:
            property_type = self.property_type

        property_type_category: None | str | Unset
        if isinstance(self.property_type_category, Unset):
            property_type_category = UNSET
        else:
            property_type_category = self.property_type_category

        room_type_category: str | Unset = UNSET
        if not isinstance(self.room_type_category, Unset):
            room_type_category = self.room_type_category.value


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

        property_size: dict[str, Any] | None | Unset
        if isinstance(self.property_size, Unset):
            property_size = UNSET
        elif isinstance(self.property_size, ListingContentUpdateRequestDetailsPropertySizeType0):
            property_size = self.property_size.to_dict()
        else:
            property_size = self.property_size

        year_built: int | None | Unset
        if isinstance(self.year_built, Unset):
            year_built = UNSET
        else:
            year_built = self.year_built

        number_of_floors: int | None | Unset
        if isinstance(self.number_of_floors, Unset):
            number_of_floors = UNSET
        else:
            number_of_floors = self.number_of_floors

        listing_floor: int | None | Unset
        if isinstance(self.listing_floor, Unset):
            listing_floor = UNSET
        else:
            listing_floor = self.listing_floor


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_type is not UNSET:
            field_dict["propertyType"] = property_type
        if property_type_category is not UNSET:
            field_dict["propertyTypeCategory"] = property_type_category
        if room_type_category is not UNSET:
            field_dict["roomTypeCategory"] = room_type_category
        if wifi_network is not UNSET:
            field_dict["wifiNetwork"] = wifi_network
        if wifi_password is not UNSET:
            field_dict["wifiPassword"] = wifi_password
        if house_manual is not UNSET:
            field_dict["houseManual"] = house_manual
        if directions is not UNSET:
            field_dict["directions"] = directions
        if property_size is not UNSET:
            field_dict["propertySize"] = property_size
        if year_built is not UNSET:
            field_dict["yearBuilt"] = year_built
        if number_of_floors is not UNSET:
            field_dict["numberOfFloors"] = number_of_floors
        if listing_floor is not UNSET:
            field_dict["listingFloor"] = listing_floor

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_content_update_request_details_property_size_type_0 import ListingContentUpdateRequestDetailsPropertySizeType0
        d = dict(src_dict)
        def _parse_property_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        property_type = _parse_property_type(d.pop("propertyType", UNSET))


        def _parse_property_type_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        property_type_category = _parse_property_type_category(d.pop("propertyTypeCategory", UNSET))


        _room_type_category = d.pop("roomTypeCategory", UNSET)
        room_type_category: ListingContentUpdateRequestDetailsRoomTypeCategory | Unset
        if isinstance(_room_type_category,  Unset):
            room_type_category = UNSET
        else:
            room_type_category = ListingContentUpdateRequestDetailsRoomTypeCategory(_room_type_category)




        def _parse_wifi_network(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wifi_network = _parse_wifi_network(d.pop("wifiNetwork", UNSET))


        def _parse_wifi_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wifi_password = _parse_wifi_password(d.pop("wifiPassword", UNSET))


        def _parse_house_manual(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        house_manual = _parse_house_manual(d.pop("houseManual", UNSET))


        def _parse_directions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        directions = _parse_directions(d.pop("directions", UNSET))


        def _parse_property_size(data: object) -> ListingContentUpdateRequestDetailsPropertySizeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                property_size_type_0 = ListingContentUpdateRequestDetailsPropertySizeType0.from_dict(data)



                return property_size_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingContentUpdateRequestDetailsPropertySizeType0 | None | Unset, data)

        property_size = _parse_property_size(d.pop("propertySize", UNSET))


        def _parse_year_built(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        year_built = _parse_year_built(d.pop("yearBuilt", UNSET))


        def _parse_number_of_floors(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        number_of_floors = _parse_number_of_floors(d.pop("numberOfFloors", UNSET))


        def _parse_listing_floor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        listing_floor = _parse_listing_floor(d.pop("listingFloor", UNSET))


        listing_content_update_request_details = cls(
            property_type=property_type,
            property_type_category=property_type_category,
            room_type_category=room_type_category,
            wifi_network=wifi_network,
            wifi_password=wifi_password,
            house_manual=house_manual,
            directions=directions,
            property_size=property_size,
            year_built=year_built,
            number_of_floors=number_of_floors,
            listing_floor=listing_floor,
        )


        listing_content_update_request_details.additional_properties = d
        return listing_content_update_request_details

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
