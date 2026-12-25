from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_optimize_period import AirbnbOptimizePeriod





T = TypeVar("T", bound="AirbnbOptimizeOpportunitiesRefreshedPayloadOpportunitiesItem")



@_attrs_define
class AirbnbOptimizeOpportunitiesRefreshedPayloadOpportunitiesItem:
    """ 
        Attributes:
            id (str):
            booking_period (AirbnbOptimizePeriod | None):
            stay_period (AirbnbOptimizePeriod | None):
            updated_at (datetime.datetime | None):
     """

    id: str
    booking_period: AirbnbOptimizePeriod | None
    stay_period: AirbnbOptimizePeriod | None
    updated_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        id = self.id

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "bookingPeriod": booking_period,
            "stayPeriod": stay_period,
            "updatedAt": updated_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        d = dict(src_dict)
        id = d.pop("id")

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


        airbnb_optimize_opportunities_refreshed_payload_opportunities_item = cls(
            id=id,
            booking_period=booking_period,
            stay_period=stay_period,
            updated_at=updated_at,
        )


        airbnb_optimize_opportunities_refreshed_payload_opportunities_item.additional_properties = d
        return airbnb_optimize_opportunities_refreshed_payload_opportunities_item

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
