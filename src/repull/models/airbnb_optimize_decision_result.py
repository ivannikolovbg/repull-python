from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_decision_result_airbnb_status_type_1 import AirbnbOptimizeDecisionResultAirbnbStatusType1
from ..models.airbnb_optimize_decision_result_airbnb_status_type_2_type_1 import AirbnbOptimizeDecisionResultAirbnbStatusType2Type1
from ..models.airbnb_optimize_decision_result_airbnb_status_type_3_type_1 import AirbnbOptimizeDecisionResultAirbnbStatusType3Type1
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_optimize_decision import AirbnbOptimizeDecision
  from ..models.airbnb_optimize_declined_night import AirbnbOptimizeDeclinedNight
  from ..models.airbnb_optimize_hold import AirbnbOptimizeHold
  from ..models.airbnb_optimize_period import AirbnbOptimizePeriod





T = TypeVar("T", bound="AirbnbOptimizeDecisionResult")



@_attrs_define
class AirbnbOptimizeDecisionResult:
    """ 
        Attributes:
            listing_id (str):  Example: 12345.
            opportunity_id (str):
            activated (bool):
            decision (AirbnbOptimizeDecision | None):
            held_nights (list[AirbnbOptimizePeriod]): The nights kept for Airbnb.
            excluded_nights (list[datetime.date]):
            declined_nights (list[AirbnbOptimizeDeclinedNight]): Stay nights not kept for Airbnb, and why.
            airbnb_status (AirbnbOptimizeDecisionResultAirbnbStatusType1 |
                AirbnbOptimizeDecisionResultAirbnbStatusType2Type1 | AirbnbOptimizeDecisionResultAirbnbStatusType3Type1 | None):
            airbnb_error (None | str):
            holds (list[AirbnbOptimizeHold]): The listing's active holds after the decision.
     """

    listing_id: str
    opportunity_id: str
    activated: bool
    decision: AirbnbOptimizeDecision | None
    held_nights: list[AirbnbOptimizePeriod]
    excluded_nights: list[datetime.date]
    declined_nights: list[AirbnbOptimizeDeclinedNight]
    airbnb_status: AirbnbOptimizeDecisionResultAirbnbStatusType1 | AirbnbOptimizeDecisionResultAirbnbStatusType2Type1 | AirbnbOptimizeDecisionResultAirbnbStatusType3Type1 | None
    airbnb_error: None | str
    holds: list[AirbnbOptimizeHold]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_decision import AirbnbOptimizeDecision
        from ..models.airbnb_optimize_declined_night import AirbnbOptimizeDeclinedNight
        from ..models.airbnb_optimize_hold import AirbnbOptimizeHold
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        listing_id = self.listing_id

        opportunity_id = self.opportunity_id

        activated = self.activated

        decision: dict[str, Any] | None
        if isinstance(self.decision, AirbnbOptimizeDecision):
            decision = self.decision.to_dict()
        else:
            decision = self.decision

        held_nights = []
        for held_nights_item_data in self.held_nights:
            held_nights_item = held_nights_item_data.to_dict()
            held_nights.append(held_nights_item)



        excluded_nights = []
        for excluded_nights_item_data in self.excluded_nights:
            excluded_nights_item = excluded_nights_item_data.isoformat()
            excluded_nights.append(excluded_nights_item)



        declined_nights = []
        for declined_nights_item_data in self.declined_nights:
            declined_nights_item = declined_nights_item_data.to_dict()
            declined_nights.append(declined_nights_item)



        airbnb_status: None | str
        if isinstance(self.airbnb_status, AirbnbOptimizeDecisionResultAirbnbStatusType1):
            airbnb_status = self.airbnb_status.value
        elif isinstance(self.airbnb_status, AirbnbOptimizeDecisionResultAirbnbStatusType2Type1):
            airbnb_status = self.airbnb_status.value
        elif isinstance(self.airbnb_status, AirbnbOptimizeDecisionResultAirbnbStatusType3Type1):
            airbnb_status = self.airbnb_status.value
        else:
            airbnb_status = self.airbnb_status

        airbnb_error: None | str
        airbnb_error = self.airbnb_error

        holds = []
        for holds_item_data in self.holds:
            holds_item = holds_item_data.to_dict()
            holds.append(holds_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "opportunityId": opportunity_id,
            "activated": activated,
            "decision": decision,
            "heldNights": held_nights,
            "excludedNights": excluded_nights,
            "declinedNights": declined_nights,
            "airbnbStatus": airbnb_status,
            "airbnbError": airbnb_error,
            "holds": holds,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_decision import AirbnbOptimizeDecision
        from ..models.airbnb_optimize_declined_night import AirbnbOptimizeDeclinedNight
        from ..models.airbnb_optimize_hold import AirbnbOptimizeHold
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        opportunity_id = d.pop("opportunityId")

        activated = d.pop("activated")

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


        declined_nights = []
        _declined_nights = d.pop("declinedNights")
        for declined_nights_item_data in (_declined_nights):
            declined_nights_item = AirbnbOptimizeDeclinedNight.from_dict(declined_nights_item_data)



            declined_nights.append(declined_nights_item)


        def _parse_airbnb_status(data: object) -> AirbnbOptimizeDecisionResultAirbnbStatusType1 | AirbnbOptimizeDecisionResultAirbnbStatusType2Type1 | AirbnbOptimizeDecisionResultAirbnbStatusType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                airbnb_status_type_1 = AirbnbOptimizeDecisionResultAirbnbStatusType1(data)



                return airbnb_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                airbnb_status_type_2_type_1 = AirbnbOptimizeDecisionResultAirbnbStatusType2Type1(data)



                return airbnb_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                airbnb_status_type_3_type_1 = AirbnbOptimizeDecisionResultAirbnbStatusType3Type1(data)



                return airbnb_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbOptimizeDecisionResultAirbnbStatusType1 | AirbnbOptimizeDecisionResultAirbnbStatusType2Type1 | AirbnbOptimizeDecisionResultAirbnbStatusType3Type1 | None, data)

        airbnb_status = _parse_airbnb_status(d.pop("airbnbStatus"))


        def _parse_airbnb_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        airbnb_error = _parse_airbnb_error(d.pop("airbnbError"))


        holds = []
        _holds = d.pop("holds")
        for holds_item_data in (_holds):
            holds_item = AirbnbOptimizeHold.from_dict(holds_item_data)



            holds.append(holds_item)


        airbnb_optimize_decision_result = cls(
            listing_id=listing_id,
            opportunity_id=opportunity_id,
            activated=activated,
            decision=decision,
            held_nights=held_nights,
            excluded_nights=excluded_nights,
            declined_nights=declined_nights,
            airbnb_status=airbnb_status,
            airbnb_error=airbnb_error,
            holds=holds,
        )


        airbnb_optimize_decision_result.additional_properties = d
        return airbnb_optimize_decision_result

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
