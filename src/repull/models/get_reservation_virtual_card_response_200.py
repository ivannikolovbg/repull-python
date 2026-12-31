from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_reservation_virtual_card_response_200_source import GetReservationVirtualCardResponse200Source
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="GetReservationVirtualCardResponse200")



@_attrs_define
class GetReservationVirtualCardResponse200:
    """ The channel's one-off virtual card for this reservation, in full.

        Attributes:
            reservation_id (str): The Repull reservation id. Example: 987610.
            channel (None | str): The channel that issued the card (e.g. `expedia`). Example: expedia.
            card_number (str): The full card number, digits only. Example: 5555555555554444.
            expiry (None | str): Expiry as `MM/YYYY`. Example: 03/2027.
            cvc (None | str): The security code. `null` when the channel did not give one. Example: 737.
            holder (None | str): Name on the card, as the channel gives it. Example: Expedia VirtualCard.
            brand (None | str): Card brand (e.g. `mastercard`, `visa`). Example: mastercard.
            last4 (str): Last 4 digits of the card number. Example: 4444.
            activates_on (datetime.date | None): First day the card can be charged (YYYY-MM-DD). For Expedia, usually the
                check-in day. Example: 2027-01-10.
            expires_on (datetime.date | None): Last day of the card's expiry month (YYYY-MM-DD). Example: 2027-03-31.
            amount (float | None): What the card can be charged for, when known: the balance the channel states, else the
                booking's payout. Example: 812.4.
            currency (None | str): ISO 4217 currency of `amount`. Example: USD.
            source (GetReservationVirtualCardResponse200Source): Where Repull got the card: `email` (Expedia's booking
                email), `partner_central` (Expedia Partner Central), `channel` (the channel's booking data). Example: email.
     """

    reservation_id: str
    channel: None | str
    card_number: str
    expiry: None | str
    cvc: None | str
    holder: None | str
    brand: None | str
    last4: str
    activates_on: datetime.date | None
    expires_on: datetime.date | None
    amount: float | None
    currency: None | str
    source: GetReservationVirtualCardResponse200Source
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reservation_id = self.reservation_id

        channel: None | str
        channel = self.channel

        card_number = self.card_number

        expiry: None | str
        expiry = self.expiry

        cvc: None | str
        cvc = self.cvc

        holder: None | str
        holder = self.holder

        brand: None | str
        brand = self.brand

        last4 = self.last4

        activates_on: None | str
        if isinstance(self.activates_on, datetime.date):
            activates_on = self.activates_on.isoformat()
        else:
            activates_on = self.activates_on

        expires_on: None | str
        if isinstance(self.expires_on, datetime.date):
            expires_on = self.expires_on.isoformat()
        else:
            expires_on = self.expires_on

        amount: float | None
        amount = self.amount

        currency: None | str
        currency = self.currency

        source = self.source.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reservationId": reservation_id,
            "channel": channel,
            "cardNumber": card_number,
            "expiry": expiry,
            "cvc": cvc,
            "holder": holder,
            "brand": brand,
            "last4": last4,
            "activatesOn": activates_on,
            "expiresOn": expires_on,
            "amount": amount,
            "currency": currency,
            "source": source,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reservation_id = d.pop("reservationId")

        def _parse_channel(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel = _parse_channel(d.pop("channel"))


        card_number = d.pop("cardNumber")

        def _parse_expiry(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expiry = _parse_expiry(d.pop("expiry"))


        def _parse_cvc(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cvc = _parse_cvc(d.pop("cvc"))


        def _parse_holder(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        holder = _parse_holder(d.pop("holder"))


        def _parse_brand(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        brand = _parse_brand(d.pop("brand"))


        last4 = d.pop("last4")

        def _parse_activates_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                activates_on_type_0 = isoparse(data).date()



                return activates_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        activates_on = _parse_activates_on(d.pop("activatesOn"))


        def _parse_expires_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_on_type_0 = isoparse(data).date()



                return expires_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        expires_on = _parse_expires_on(d.pop("expiresOn"))


        def _parse_amount(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        amount = _parse_amount(d.pop("amount"))


        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))


        source = GetReservationVirtualCardResponse200Source(d.pop("source"))




        get_reservation_virtual_card_response_200 = cls(
            reservation_id=reservation_id,
            channel=channel,
            card_number=card_number,
            expiry=expiry,
            cvc=cvc,
            holder=holder,
            brand=brand,
            last4=last4,
            activates_on=activates_on,
            expires_on=expires_on,
            amount=amount,
            currency=currency,
            source=source,
        )


        get_reservation_virtual_card_response_200.additional_properties = d
        return get_reservation_virtual_card_response_200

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
