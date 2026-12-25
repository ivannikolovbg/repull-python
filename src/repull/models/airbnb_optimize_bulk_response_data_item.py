from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_bulk_response_data_item_airbnb_status_type_1 import AirbnbOptimizeBulkResponseDataItemAirbnbStatusType1
from ..models.airbnb_optimize_bulk_response_data_item_airbnb_status_type_2_type_1 import AirbnbOptimizeBulkResponseDataItemAirbnbStatusType2Type1
from ..models.airbnb_optimize_bulk_response_data_item_airbnb_status_type_3_type_1 import AirbnbOptimizeBulkResponseDataItemAirbnbStatusType3Type1
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_optimize_bulk_response_data_item_error_type_0 import AirbnbOptimizeBulkResponseDataItemErrorType0
  from ..models.airbnb_optimize_declined_night import AirbnbOptimizeDeclinedNight
  from ..models.airbnb_optimize_period import AirbnbOptimizePeriod





T = TypeVar("T", bound="AirbnbOptimizeBulkResponseDataItem")



@_attrs_define
class AirbnbOptimizeBulkResponseDataItem:
    """ 
        Attributes:
            listing_id (None | str):
            opportunity_id (str):
            ok (bool):
            status (int): The status the single route would answer: `200`, `202` (Airbnb has the opt-in, the nights are
                still being closed elsewhere), or the error status.
            error (AirbnbOptimizeBulkResponseDataItemErrorType0 | None):
            held_nights (list[AirbnbOptimizePeriod]):
            declined_nights (list[AirbnbOptimizeDeclinedNight]):
            airbnb_status (AirbnbOptimizeBulkResponseDataItemAirbnbStatusType1 |
                AirbnbOptimizeBulkResponseDataItemAirbnbStatusType2Type1 |
                AirbnbOptimizeBulkResponseDataItemAirbnbStatusType3Type1 | None):
     """

    listing_id: None | str
    opportunity_id: str
    ok: bool
    status: int
    error: AirbnbOptimizeBulkResponseDataItemErrorType0 | None
    held_nights: list[AirbnbOptimizePeriod]
    declined_nights: list[AirbnbOptimizeDeclinedNight]
    airbnb_status: AirbnbOptimizeBulkResponseDataItemAirbnbStatusType1 | AirbnbOptimizeBulkResponseDataItemAirbnbStatusType2Type1 | AirbnbOptimizeBulkResponseDataItemAirbnbStatusType3Type1 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_bulk_response_data_item_error_type_0 import AirbnbOptimizeBulkResponseDataItemErrorType0
        from ..models.airbnb_optimize_declined_night import AirbnbOptimizeDeclinedNight
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        listing_id: None | str
        listing_id = self.listing_id

        opportunity_id = self.opportunity_id

        ok = self.ok

        status = self.status

        error: dict[str, Any] | None
        if isinstance(self.error, AirbnbOptimizeBulkResponseDataItemErrorType0):
            error = self.error.to_dict()
        else:
            error = self.error

        held_nights = []
        for held_nights_item_data in self.held_nights:
            held_nights_item = held_nights_item_data.to_dict()
            held_nights.append(held_nights_item)



        declined_nights = []
        for declined_nights_item_data in self.declined_nights:
            declined_nights_item = declined_nights_item_data.to_dict()
            declined_nights.append(declined_nights_item)



        airbnb_status: None | str
        if isinstance(self.airbnb_status, AirbnbOptimizeBulkResponseDataItemAirbnbStatusType1):
            airbnb_status = self.airbnb_status.value
        elif isinstance(self.airbnb_status, AirbnbOptimizeBulkResponseDataItemAirbnbStatusType2Type1):
            airbnb_status = self.airbnb_status.value
        elif isinstance(self.airbnb_status, AirbnbOptimizeBulkResponseDataItemAirbnbStatusType3Type1):
            airbnb_status = self.airbnb_status.value
        else:
            airbnb_status = self.airbnb_status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "opportunityId": opportunity_id,
            "ok": ok,
            "status": status,
            "error": error,
            "heldNights": held_nights,
            "declinedNights": declined_nights,
            "airbnbStatus": airbnb_status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_bulk_response_data_item_error_type_0 import AirbnbOptimizeBulkResponseDataItemErrorType0
        from ..models.airbnb_optimize_declined_night import AirbnbOptimizeDeclinedNight
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        d = dict(src_dict)
        def _parse_listing_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        listing_id = _parse_listing_id(d.pop("listingId"))


        opportunity_id = d.pop("opportunityId")

        ok = d.pop("ok")

        status = d.pop("status")

        def _parse_error(data: object) -> AirbnbOptimizeBulkResponseDataItemErrorType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = AirbnbOptimizeBulkResponseDataItemErrorType0.from_dict(data)



                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbOptimizeBulkResponseDataItemErrorType0 | None, data)

        error = _parse_error(d.pop("error"))


        held_nights = []
        _held_nights = d.pop("heldNights")
        for held_nights_item_data in (_held_nights):
            held_nights_item = AirbnbOptimizePeriod.from_dict(held_nights_item_data)



            held_nights.append(held_nights_item)


        declined_nights = []
        _declined_nights = d.pop("declinedNights")
        for declined_nights_item_data in (_declined_nights):
            declined_nights_item = AirbnbOptimizeDeclinedNight.from_dict(declined_nights_item_data)



            declined_nights.append(declined_nights_item)


        def _parse_airbnb_status(data: object) -> AirbnbOptimizeBulkResponseDataItemAirbnbStatusType1 | AirbnbOptimizeBulkResponseDataItemAirbnbStatusType2Type1 | AirbnbOptimizeBulkResponseDataItemAirbnbStatusType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                airbnb_status_type_1 = AirbnbOptimizeBulkResponseDataItemAirbnbStatusType1(data)



                return airbnb_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                airbnb_status_type_2_type_1 = AirbnbOptimizeBulkResponseDataItemAirbnbStatusType2Type1(data)



                return airbnb_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                airbnb_status_type_3_type_1 = AirbnbOptimizeBulkResponseDataItemAirbnbStatusType3Type1(data)



                return airbnb_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbOptimizeBulkResponseDataItemAirbnbStatusType1 | AirbnbOptimizeBulkResponseDataItemAirbnbStatusType2Type1 | AirbnbOptimizeBulkResponseDataItemAirbnbStatusType3Type1 | None, data)

        airbnb_status = _parse_airbnb_status(d.pop("airbnbStatus"))


        airbnb_optimize_bulk_response_data_item = cls(
            listing_id=listing_id,
            opportunity_id=opportunity_id,
            ok=ok,
            status=status,
            error=error,
            held_nights=held_nights,
            declined_nights=declined_nights,
            airbnb_status=airbnb_status,
        )


        airbnb_optimize_bulk_response_data_item.additional_properties = d
        return airbnb_optimize_bulk_response_data_item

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
