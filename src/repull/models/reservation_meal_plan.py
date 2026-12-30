from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reservation_meal_plan_code import ReservationMealPlanCode
from typing import cast






T = TypeVar("T", bound="ReservationMealPlan")



@_attrs_define
class ReservationMealPlan:
    """ The meals a booking includes, as a code you can branch on and the channel's own words.

        Attributes:
            code (ReservationMealPlanCode): What is included. `none` = no meals (room only, or meals offered at extra cost).
                `half_board` = breakfast and dinner; `full_board` = breakfast, lunch and dinner. `other` = the channel stated a
                meal plan in words Repull can't map — read `label`. The same codes as `mealPlan` on listing rate plans, plus
                `other`. Example: breakfast.
            label (None | str): The channel's own words, in the language the channel used (Booking.com writes it in the
                property contact's language). `null` when the channel gave none. Example: Breakfast is included in the room
                rate..
     """

    code: ReservationMealPlanCode
    label: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        label: None | str
        label = self.label


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "label": label,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = ReservationMealPlanCode(d.pop("code"))




        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))


        reservation_meal_plan = cls(
            code=code,
            label=label,
        )


        reservation_meal_plan.additional_properties = d
        return reservation_meal_plan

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
