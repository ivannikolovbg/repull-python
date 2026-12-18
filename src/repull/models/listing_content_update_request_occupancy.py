from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.listing_content_update_request_occupancy_bathroom_details_type_0_item import ListingContentUpdateRequestOccupancyBathroomDetailsType0Item





T = TypeVar("T", bound="ListingContentUpdateRequestOccupancy")



@_attrs_define
class ListingContentUpdateRequestOccupancy:
    """ 
        Attributes:
            max_guests (int | None | Unset):
            bedrooms (int | None | Unset):
            beds (int | None | Unset):
            bathrooms (float | None | Unset): Decimal, e.g. 1.5 (0 to 20, in halves). Booking.com: the room gets this many
                bathrooms (a half bathroom counts as one); when it already has that many, Booking.com's own bathrooms (and where
                they are) are left alone. Send `bathroomDetails` to say what they are. Example: 2.
            max_adults (int | None | Unset): Max adults, at most `maxGuests`. Booking.com: the room's max adults (an RLO
                rate is priced for up to this many). `null`: same as `maxGuests`, which is what Booking.com gets when this is
                not set. Example: 4.
            max_children (int | None | Unset): Max children (ages 3-17), at most `maxGuests`. Booking.com: the room's max
                children. `null`: the Booking.com room keeps its own value. Example: 2.
            bathroom_details (list[ListingContentUpdateRequestOccupancyBathroomDetailsType0Item] | None | Unset): The
                bathrooms, one entry each. Booking.com: the room gets exactly these (it replaces Booking.com's list). `[]` = no
                bathrooms; `null` clears it, so only `bathrooms` (the count) is sent. Example: [{'type': 'private', 'location':
                'ensuite'}, {'type': 'shared', 'location': 'down_the_hall'}].
     """

    max_guests: int | None | Unset = UNSET
    bedrooms: int | None | Unset = UNSET
    beds: int | None | Unset = UNSET
    bathrooms: float | None | Unset = UNSET
    max_adults: int | None | Unset = UNSET
    max_children: int | None | Unset = UNSET
    bathroom_details: list[ListingContentUpdateRequestOccupancyBathroomDetailsType0Item] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_content_update_request_occupancy_bathroom_details_type_0_item import ListingContentUpdateRequestOccupancyBathroomDetailsType0Item
        max_guests: int | None | Unset
        if isinstance(self.max_guests, Unset):
            max_guests = UNSET
        else:
            max_guests = self.max_guests

        bedrooms: int | None | Unset
        if isinstance(self.bedrooms, Unset):
            bedrooms = UNSET
        else:
            bedrooms = self.bedrooms

        beds: int | None | Unset
        if isinstance(self.beds, Unset):
            beds = UNSET
        else:
            beds = self.beds

        bathrooms: float | None | Unset
        if isinstance(self.bathrooms, Unset):
            bathrooms = UNSET
        else:
            bathrooms = self.bathrooms

        max_adults: int | None | Unset
        if isinstance(self.max_adults, Unset):
            max_adults = UNSET
        else:
            max_adults = self.max_adults

        max_children: int | None | Unset
        if isinstance(self.max_children, Unset):
            max_children = UNSET
        else:
            max_children = self.max_children

        bathroom_details: list[dict[str, Any]] | None | Unset
        if isinstance(self.bathroom_details, Unset):
            bathroom_details = UNSET
        elif isinstance(self.bathroom_details, list):
            bathroom_details = []
            for bathroom_details_type_0_item_data in self.bathroom_details:
                bathroom_details_type_0_item = bathroom_details_type_0_item_data.to_dict()
                bathroom_details.append(bathroom_details_type_0_item)


        else:
            bathroom_details = self.bathroom_details


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if max_guests is not UNSET:
            field_dict["maxGuests"] = max_guests
        if bedrooms is not UNSET:
            field_dict["bedrooms"] = bedrooms
        if beds is not UNSET:
            field_dict["beds"] = beds
        if bathrooms is not UNSET:
            field_dict["bathrooms"] = bathrooms
        if max_adults is not UNSET:
            field_dict["maxAdults"] = max_adults
        if max_children is not UNSET:
            field_dict["maxChildren"] = max_children
        if bathroom_details is not UNSET:
            field_dict["bathroomDetails"] = bathroom_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_content_update_request_occupancy_bathroom_details_type_0_item import ListingContentUpdateRequestOccupancyBathroomDetailsType0Item
        d = dict(src_dict)
        def _parse_max_guests(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_guests = _parse_max_guests(d.pop("maxGuests", UNSET))


        def _parse_bedrooms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bedrooms = _parse_bedrooms(d.pop("bedrooms", UNSET))


        def _parse_beds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        beds = _parse_beds(d.pop("beds", UNSET))


        def _parse_bathrooms(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        bathrooms = _parse_bathrooms(d.pop("bathrooms", UNSET))


        def _parse_max_adults(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_adults = _parse_max_adults(d.pop("maxAdults", UNSET))


        def _parse_max_children(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_children = _parse_max_children(d.pop("maxChildren", UNSET))


        def _parse_bathroom_details(data: object) -> list[ListingContentUpdateRequestOccupancyBathroomDetailsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                bathroom_details_type_0 = []
                _bathroom_details_type_0 = data
                for bathroom_details_type_0_item_data in (_bathroom_details_type_0):
                    bathroom_details_type_0_item = ListingContentUpdateRequestOccupancyBathroomDetailsType0Item.from_dict(bathroom_details_type_0_item_data)



                    bathroom_details_type_0.append(bathroom_details_type_0_item)

                return bathroom_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ListingContentUpdateRequestOccupancyBathroomDetailsType0Item] | None | Unset, data)

        bathroom_details = _parse_bathroom_details(d.pop("bathroomDetails", UNSET))


        listing_content_update_request_occupancy = cls(
            max_guests=max_guests,
            bedrooms=bedrooms,
            beds=beds,
            bathrooms=bathrooms,
            max_adults=max_adults,
            max_children=max_children,
            bathroom_details=bathroom_details,
        )


        listing_content_update_request_occupancy.additional_properties = d
        return listing_content_update_request_occupancy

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
