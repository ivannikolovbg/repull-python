from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_opportunity_state import AirbnbOptimizeOpportunityState
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_optimize_decision import AirbnbOptimizeDecision
  from ..models.airbnb_optimize_period import AirbnbOptimizePeriod





T = TypeVar("T", bound="AirbnbOptimizeOpportunity")



@_attrs_define
class AirbnbOptimizeOpportunity:
    """ Nights Airbnb expects to sell well for this listing. Opting in keeps the stay nights for Airbnb only while the
    booking period runs. Airbnb's demand insight is not a guarantee of bookings.

        Attributes:
            id (str): Airbnb's id for the opportunity. Pass it as `{opportunityId}`. Example:
                f7d9c2a4-5b1e-4f0a-9c3d-2e8b6a1f4d70.
            listing_id (str):  Example: 12345.
            airbnb_listing_id (str):  Example: 1234567890123456789.
            state (AirbnbOptimizeOpportunityState): `open`: no decision yet. `opted_in` / `opted_out`: the latest decision.
                `expired`: the booking period is over. `gone`: Airbnb withdrew it.
            booking_period (AirbnbOptimizePeriod | None): When guests book: while today is inside it, the held stay nights
                sell on Airbnb only.
            stay_period (AirbnbOptimizePeriod | None): The nights Airbnb offers to optimize.
            updated_at (datetime.datetime | None): When Airbnb last changed the opportunity.
            gone_at (datetime.datetime | None): When Airbnb withdrew it.
            decision (AirbnbOptimizeDecision | None):
     """

    id: str
    listing_id: str
    airbnb_listing_id: str
    state: AirbnbOptimizeOpportunityState
    booking_period: AirbnbOptimizePeriod | None
    stay_period: AirbnbOptimizePeriod | None
    updated_at: datetime.datetime | None
    gone_at: datetime.datetime | None
    decision: AirbnbOptimizeDecision | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_decision import AirbnbOptimizeDecision
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        id = self.id

        listing_id = self.listing_id

        airbnb_listing_id = self.airbnb_listing_id

        state = self.state.value

        booking_period: dict[str, Any] | None
        if isinstance(self.booking_period, AirbnbOptimizePeriod):
            booking_period = self.booking_period.to_dict()
        else:
            booking_period = self.booking_period

        stay_period: dict[str, Any] | None
        if isinstance(self.stay_period, AirbnbOptimizePeriod):
            stay_period = self.stay_period.to_dict()
        else:
            stay_period = self.stay_period

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        gone_at: None | str
        if isinstance(self.gone_at, datetime.datetime):
            gone_at = self.gone_at.isoformat()
        else:
            gone_at = self.gone_at

        decision: dict[str, Any] | None
        if isinstance(self.decision, AirbnbOptimizeDecision):
            decision = self.decision.to_dict()
        else:
            decision = self.decision


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "listingId": listing_id,
            "airbnbListingId": airbnb_listing_id,
            "state": state,
            "bookingPeriod": booking_period,
            "stayPeriod": stay_period,
            "updatedAt": updated_at,
            "goneAt": gone_at,
            "decision": decision,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_decision import AirbnbOptimizeDecision
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        d = dict(src_dict)
        id = d.pop("id")

        listing_id = d.pop("listingId")

        airbnb_listing_id = d.pop("airbnbListingId")

        state = AirbnbOptimizeOpportunityState(d.pop("state"))




        def _parse_booking_period(data: object) -> AirbnbOptimizePeriod | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                booking_period_type_1 = AirbnbOptimizePeriod.from_dict(data)



                return booking_period_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbOptimizePeriod | None, data)

        booking_period = _parse_booking_period(d.pop("bookingPeriod"))


        def _parse_stay_period(data: object) -> AirbnbOptimizePeriod | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stay_period_type_1 = AirbnbOptimizePeriod.from_dict(data)



                return stay_period_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbOptimizePeriod | None, data)

        stay_period = _parse_stay_period(d.pop("stayPeriod"))


        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = isoparse(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


        def _parse_gone_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                gone_at_type_0 = isoparse(data)



                return gone_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        gone_at = _parse_gone_at(d.pop("goneAt"))


        def _parse_decision(data: object) -> AirbnbOptimizeDecision | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                decision_type_1 = AirbnbOptimizeDecision.from_dict(data)



                return decision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbOptimizeDecision | None, data)

        decision = _parse_decision(d.pop("decision"))


        airbnb_optimize_opportunity = cls(
            id=id,
            listing_id=listing_id,
            airbnb_listing_id=airbnb_listing_id,
            state=state,
            booking_period=booking_period,
            stay_period=stay_period,
            updated_at=updated_at,
            gone_at=gone_at,
            decision=decision,
        )


        airbnb_optimize_opportunity.additional_properties = d
        return airbnb_optimize_opportunity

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
