from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AirbnbAlterationCreateRequestGuestDetails")



@_attrs_define
class AirbnbAlterationCreateRequestGuestDetails:
    """ The new guest count broken down by type, for a change that involves children, infants or pets. `number_of_guests` is
    required inside it and must equal the top-level `number_of_guests` when both are sent. **Children need ages:**
    Airbnb refuses an alteration that sends `number_of_children` without `child_ages` (`422 airbnb_rejected`), so send
    one age per child.

        Attributes:
            number_of_guests (int): Total guests. Example: 4.
            number_of_adults (int | Unset):  Example: 2.
            number_of_children (int | Unset):  Example: 2.
            child_ages (list[int] | Unset): Age of each child, 0-17. One entry per child: its length must equal
                `number_of_children`, else `422 invalid_params` on `guest_details.child_ages`. Example: [4, 11].
            number_of_infants (int | Unset):
            number_of_pets (int | Unset):
     """

    number_of_guests: int
    number_of_adults: int | Unset = UNSET
    number_of_children: int | Unset = UNSET
    child_ages: list[int] | Unset = UNSET
    number_of_infants: int | Unset = UNSET
    number_of_pets: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        number_of_guests = self.number_of_guests

        number_of_adults = self.number_of_adults

        number_of_children = self.number_of_children

        child_ages: list[int] | Unset = UNSET
        if not isinstance(self.child_ages, Unset):
            child_ages = self.child_ages



        number_of_infants = self.number_of_infants

        number_of_pets = self.number_of_pets


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "number_of_guests": number_of_guests,
        })
        if number_of_adults is not UNSET:
            field_dict["number_of_adults"] = number_of_adults
        if number_of_children is not UNSET:
            field_dict["number_of_children"] = number_of_children
        if child_ages is not UNSET:
            field_dict["child_ages"] = child_ages
        if number_of_infants is not UNSET:
            field_dict["number_of_infants"] = number_of_infants
        if number_of_pets is not UNSET:
            field_dict["number_of_pets"] = number_of_pets

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number_of_guests = d.pop("number_of_guests")

        number_of_adults = d.pop("number_of_adults", UNSET)

        number_of_children = d.pop("number_of_children", UNSET)

        child_ages = cast(list[int], d.pop("child_ages", UNSET))


        number_of_infants = d.pop("number_of_infants", UNSET)

        number_of_pets = d.pop("number_of_pets", UNSET)

        airbnb_alteration_create_request_guest_details = cls(
            number_of_guests=number_of_guests,
            number_of_adults=number_of_adults,
            number_of_children=number_of_children,
            child_ages=child_ages,
            number_of_infants=number_of_infants,
            number_of_pets=number_of_pets,
        )

        return airbnb_alteration_create_request_guest_details

