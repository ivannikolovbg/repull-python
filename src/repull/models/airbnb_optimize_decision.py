from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_decision_airbnb_status import AirbnbOptimizeDecisionAirbnbStatus
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_optimize_period import AirbnbOptimizePeriod





T = TypeVar("T", bound="AirbnbOptimizeDecision")



@_attrs_define
class AirbnbOptimizeDecision:
    """ The latest opt-in or opt-out for an opportunity.

        Attributes:
            activated (bool): `true`: opted in. `false`: opted out.
            held_nights (list[AirbnbOptimizePeriod]): On an opt-in: the nights kept for Airbnb (sent to Airbnb, closed on
                the other channels during the booking period).
            excluded_nights (list[datetime.date]): Nights you asked to keep open on the other channels.
            decided_at (datetime.datetime):
            airbnb_status (AirbnbOptimizeDecisionAirbnbStatus): Whether Airbnb has the decision. `confirmed`: Airbnb has it.
                `retrying`: Airbnb could not be reached; Repull retries every hour. `rolled_back`: the opt-in was withdrawn
                because the nights could not be closed elsewhere. `failed` / `not_enabled`: Airbnb refused it.
            airbnb_error (None | str): Why, when `airbnbStatus` is not `confirmed`.
     """

    activated: bool
    held_nights: list[AirbnbOptimizePeriod]
    excluded_nights: list[datetime.date]
    decided_at: datetime.datetime
    airbnb_status: AirbnbOptimizeDecisionAirbnbStatus
    airbnb_error: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        activated = self.activated

        held_nights = []
        for held_nights_item_data in self.held_nights:
            held_nights_item = held_nights_item_data.to_dict()
            held_nights.append(held_nights_item)



        excluded_nights = []
        for excluded_nights_item_data in self.excluded_nights:
            excluded_nights_item = excluded_nights_item_data.isoformat()
            excluded_nights.append(excluded_nights_item)



        decided_at = self.decided_at.isoformat()

        airbnb_status = self.airbnb_status.value

        airbnb_error: None | str
        airbnb_error = self.airbnb_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "activated": activated,
            "heldNights": held_nights,
            "excludedNights": excluded_nights,
            "decidedAt": decided_at,
            "airbnbStatus": airbnb_status,
            "airbnbError": airbnb_error,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        d = dict(src_dict)
        activated = d.pop("activated")

        held_nights = []
        _held_nights = d.pop("heldNights")
        for held_nights_item_data in (_held_nights):
            held_nights_item = AirbnbOptimizePeriod.from_dict(held_nights_item_data)



            held_nights.append(held_nights_item)


        excluded_nights = []
        _excluded_nights = d.pop("excludedNights")
        for excluded_nights_item_data in (_excluded_nights):
            excluded_nights_item = isoparse(excluded_nights_item_data).date()



            excluded_nights.append(excluded_nights_item)


        decided_at = isoparse(d.pop("decidedAt"))




        airbnb_status = AirbnbOptimizeDecisionAirbnbStatus(d.pop("airbnbStatus"))




        def _parse_airbnb_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        airbnb_error = _parse_airbnb_error(d.pop("airbnbError"))


        airbnb_optimize_decision = cls(
            activated=activated,
            held_nights=held_nights,
            excluded_nights=excluded_nights,
            decided_at=decided_at,
            airbnb_status=airbnb_status,
            airbnb_error=airbnb_error,
        )


        airbnb_optimize_decision.additional_properties = d
        return airbnb_optimize_decision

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
