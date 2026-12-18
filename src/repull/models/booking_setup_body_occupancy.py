from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_setup_body_occupancy_bathroom_details_item import BookingSetupBodyOccupancyBathroomDetailsItem





T = TypeVar("T", bound="BookingSetupBodyOccupancy")



@_attrs_define
class BookingSetupBodyOccupancy:
    """ `create-property`: saved on the listing first (as `PUT /v1/listings/{id}/content` `occupancy` would), then the room
    is created from it. Same fields and rules as there.

        Attributes:
            max_guests (int | Unset):  Example: 6.
            max_adults (int | Unset): At most `maxGuests`. Default: `maxGuests`. Example: 4.
            max_children (int | Unset):  Example: 2.
            bedrooms (int | Unset):  Example: 2.
            beds (int | Unset):  Example: 3.
            bathrooms (float | Unset):  Example: 2.
            bathroom_details (list[BookingSetupBodyOccupancyBathroomDetailsItem] | Unset):  Example: [{'type': 'private',
                'location': 'ensuite'}, {'type': 'private', 'location': 'inside_the_unit'}].
     """

    max_guests: int | Unset = UNSET
    max_adults: int | Unset = UNSET
    max_children: int | Unset = UNSET
    bedrooms: int | Unset = UNSET
    beds: int | Unset = UNSET
    bathrooms: float | Unset = UNSET
    bathroom_details: list[BookingSetupBodyOccupancyBathroomDetailsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_setup_body_occupancy_bathroom_details_item import BookingSetupBodyOccupancyBathroomDetailsItem
        max_guests = self.max_guests

        max_adults = self.max_adults

        max_children = self.max_children

        bedrooms = self.bedrooms

        beds = self.beds

        bathrooms = self.bathrooms

        bathroom_details: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bathroom_details, Unset):
            bathroom_details = []
            for bathroom_details_item_data in self.bathroom_details:
                bathroom_details_item = bathroom_details_item_data.to_dict()
                bathroom_details.append(bathroom_details_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if max_guests is not UNSET:
            field_dict["maxGuests"] = max_guests
        if max_adults is not UNSET:
            field_dict["maxAdults"] = max_adults
        if max_children is not UNSET:
            field_dict["maxChildren"] = max_children
        if bedrooms is not UNSET:
            field_dict["bedrooms"] = bedrooms
        if beds is not UNSET:
            field_dict["beds"] = beds
        if bathrooms is not UNSET:
            field_dict["bathrooms"] = bathrooms
        if bathroom_details is not UNSET:
            field_dict["bathroomDetails"] = bathroom_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_setup_body_occupancy_bathroom_details_item import BookingSetupBodyOccupancyBathroomDetailsItem
        d = dict(src_dict)
        max_guests = d.pop("maxGuests", UNSET)

        max_adults = d.pop("maxAdults", UNSET)

        max_children = d.pop("maxChildren", UNSET)

        bedrooms = d.pop("bedrooms", UNSET)

        beds = d.pop("beds", UNSET)

        bathrooms = d.pop("bathrooms", UNSET)

        _bathroom_details = d.pop("bathroomDetails", UNSET)
        bathroom_details: list[BookingSetupBodyOccupancyBathroomDetailsItem] | Unset = UNSET
        if _bathroom_details is not UNSET:
            bathroom_details = []
            for bathroom_details_item_data in _bathroom_details:
                bathroom_details_item = BookingSetupBodyOccupancyBathroomDetailsItem.from_dict(bathroom_details_item_data)



                bathroom_details.append(bathroom_details_item)


        booking_setup_body_occupancy = cls(
            max_guests=max_guests,
            max_adults=max_adults,
            max_children=max_children,
            bedrooms=bedrooms,
            beds=beds,
            bathrooms=bathrooms,
            bathroom_details=bathroom_details,
        )


        booking_setup_body_occupancy.additional_properties = d
        return booking_setup_body_occupancy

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
