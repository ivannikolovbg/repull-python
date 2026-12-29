from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.transaction_details_airbnb_type_0 import TransactionDetailsAirbnbType0
  from ..models.transaction_details_booking_type_0 import TransactionDetailsBookingType0
  from ..models.transaction_details_expedia_type_0 import TransactionDetailsExpediaType0
  from ..models.transaction_details_vrbo_type_0 import TransactionDetailsVrboType0





T = TypeVar("T", bound="TransactionDetails")



@_attrs_define
class TransactionDetails:
    """ The channel's own fields for this row: at most one block is set — the row's `platform` — and the others are `null`.
    A row with no channel fields of its own (some Expedia rows) has all four `null`. Always present.

        Attributes:
            airbnb (None | TransactionDetailsAirbnbType0): Airbnb settlement-ledger fields (as `GET
                /v1/channels/airbnb/transactions` served them).
            booking (None | TransactionDetailsBookingType0):
            vrbo (None | TransactionDetailsVrboType0):
            expedia (None | TransactionDetailsExpediaType0):
     """

    airbnb: None | TransactionDetailsAirbnbType0
    booking: None | TransactionDetailsBookingType0
    vrbo: None | TransactionDetailsVrboType0
    expedia: None | TransactionDetailsExpediaType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transaction_details_airbnb_type_0 import TransactionDetailsAirbnbType0
        from ..models.transaction_details_booking_type_0 import TransactionDetailsBookingType0
        from ..models.transaction_details_expedia_type_0 import TransactionDetailsExpediaType0
        from ..models.transaction_details_vrbo_type_0 import TransactionDetailsVrboType0
        airbnb: dict[str, Any] | None
        if isinstance(self.airbnb, TransactionDetailsAirbnbType0):
            airbnb = self.airbnb.to_dict()
        else:
            airbnb = self.airbnb

        booking: dict[str, Any] | None
        if isinstance(self.booking, TransactionDetailsBookingType0):
            booking = self.booking.to_dict()
        else:
            booking = self.booking

        vrbo: dict[str, Any] | None
        if isinstance(self.vrbo, TransactionDetailsVrboType0):
            vrbo = self.vrbo.to_dict()
        else:
            vrbo = self.vrbo

        expedia: dict[str, Any] | None
        if isinstance(self.expedia, TransactionDetailsExpediaType0):
            expedia = self.expedia.to_dict()
        else:
            expedia = self.expedia


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "airbnb": airbnb,
            "booking": booking,
            "vrbo": vrbo,
            "expedia": expedia,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transaction_details_airbnb_type_0 import TransactionDetailsAirbnbType0
        from ..models.transaction_details_booking_type_0 import TransactionDetailsBookingType0
        from ..models.transaction_details_expedia_type_0 import TransactionDetailsExpediaType0
        from ..models.transaction_details_vrbo_type_0 import TransactionDetailsVrboType0
        d = dict(src_dict)
        def _parse_airbnb(data: object) -> None | TransactionDetailsAirbnbType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                airbnb_type_0 = TransactionDetailsAirbnbType0.from_dict(data)



                return airbnb_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionDetailsAirbnbType0, data)

        airbnb = _parse_airbnb(d.pop("airbnb"))


        def _parse_booking(data: object) -> None | TransactionDetailsBookingType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                booking_type_0 = TransactionDetailsBookingType0.from_dict(data)



                return booking_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionDetailsBookingType0, data)

        booking = _parse_booking(d.pop("booking"))


        def _parse_vrbo(data: object) -> None | TransactionDetailsVrboType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                vrbo_type_0 = TransactionDetailsVrboType0.from_dict(data)



                return vrbo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionDetailsVrboType0, data)

        vrbo = _parse_vrbo(d.pop("vrbo"))


        def _parse_expedia(data: object) -> None | TransactionDetailsExpediaType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expedia_type_0 = TransactionDetailsExpediaType0.from_dict(data)



                return expedia_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionDetailsExpediaType0, data)

        expedia = _parse_expedia(d.pop("expedia"))


        transaction_details = cls(
            airbnb=airbnb,
            booking=booking,
            vrbo=vrbo,
            expedia=expedia,
        )


        transaction_details.additional_properties = d
        return transaction_details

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
