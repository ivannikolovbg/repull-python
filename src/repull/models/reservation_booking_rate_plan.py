from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_meal_plan import ReservationMealPlan





T = TypeVar("T", bound="ReservationBookingRatePlan")



@_attrs_define
class ReservationBookingRatePlan:
    """ The rate plan the booking was sold on, with the inclusions the channel lists for it.

        Attributes:
            id (None | str): The rate plan id from the source the booking was read from: the channel's own rate plan id for
                a booking read from the channel (Booking.com, Expedia), or the PMS's rate id for a booking that came through a
                PMS (Cloudbeds) — see the reservation's `pmsReservationId` to tell them apart. Example: 9589912.
            name (None | str): Rate plan name as that source shows it (for a booking through Cloudbeds, the rate plan's
                public name in Cloudbeds). Example: Breakfast.
            benefits (list[str]): What the rate includes, as the channel names it (e.g. `Breakfast`, `Free WiFi`). `[]` when
                the channel lists none. Example: ['Breakfast', 'Free WiFi'].
            meal_plan (None | ReservationMealPlan): The meals the booking includes. `null` when the channel did not state
                them. Booking.com: the booked room's meal plan. Expedia: the booked rate plan's meal value-adds (a plan with
                none is `none`). Bookings through Cloudbeds: the reservation's meal plans.
     """

    id: None | str
    name: None | str
    benefits: list[str]
    meal_plan: None | ReservationMealPlan
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_meal_plan import ReservationMealPlan
        id: None | str
        id = self.id

        name: None | str
        name = self.name

        benefits = self.benefits



        meal_plan: dict[str, Any] | None
        if isinstance(self.meal_plan, ReservationMealPlan):
            meal_plan = self.meal_plan.to_dict()
        else:
            meal_plan = self.meal_plan


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "benefits": benefits,
            "mealPlan": meal_plan,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_meal_plan import ReservationMealPlan
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        benefits = cast(list[str], d.pop("benefits"))


        def _parse_meal_plan(data: object) -> None | ReservationMealPlan:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                meal_plan_type_1 = ReservationMealPlan.from_dict(data)



                return meal_plan_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationMealPlan, data)

        meal_plan = _parse_meal_plan(d.pop("mealPlan"))


        reservation_booking_rate_plan = cls(
            id=id,
            name=name,
            benefits=benefits,
            meal_plan=meal_plan,
        )


        reservation_booking_rate_plan.additional_properties = d
        return reservation_booking_rate_plan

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
