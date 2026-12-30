from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_card_response_200_status import GetCardResponse200Status
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_card_response_200_reveals_item import GetCardResponse200RevealsItem





T = TypeVar("T", bound="GetCardResponse200")



@_attrs_define
class GetCardResponse200:
    """ 
        Attributes:
            token (None | str): The card token (`card_…`). `null` only while the vault is suspended and the card has not
                been tokenized yet (`status: "vault_suspended"`). Example: card_7Hq2LmX9pR4tVb8KzN3wYc6D.
            brand (None | str): Card brand as the channel reports it. Example: mastercard.
            last4 (None | str): Last 4 digits. Example: 4444.
            exp_month (int | None):  Example: 3.
            exp_year (int | None):  Example: 2027.
            holder_name (None | str):  Example: Expedia VirtualCard.
            is_virtual (bool): A channel's one-off virtual card (for example Expedia Collect or a Booking.com virtual card).
                Example: True.
            chargeable_from (datetime.date | None): First day a virtual card can be charged (YYYY-MM-DD). Example:
                2027-01-10.
            status (GetCardResponse200Status): `active` — stored, can be revealed. `deleted` — number and security code
                wiped (`DELETE /v1/cards/{token}` or `deleteAfterDays` after check-out). `expired` — the card's expiry month has
                passed. `vault_suspended` — the card arrived while the vault was suspended for an unpaid invoice; it is
                tokenized when the invoice is paid. Example: active.
            reservation_id (None | str):  Example: 700501.
            tokenized_at (datetime.datetime | None):  Example: 2026-12-30T17:00:00.000Z.
            deleted_at (datetime.datetime | None):
            reveals (list[GetCardResponse200RevealsItem]):
     """

    token: None | str
    brand: None | str
    last4: None | str
    exp_month: int | None
    exp_year: int | None
    holder_name: None | str
    is_virtual: bool
    chargeable_from: datetime.date | None
    status: GetCardResponse200Status
    reservation_id: None | str
    tokenized_at: datetime.datetime | None
    deleted_at: datetime.datetime | None
    reveals: list[GetCardResponse200RevealsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_card_response_200_reveals_item import GetCardResponse200RevealsItem
        token: None | str
        token = self.token

        brand: None | str
        brand = self.brand

        last4: None | str
        last4 = self.last4

        exp_month: int | None
        exp_month = self.exp_month

        exp_year: int | None
        exp_year = self.exp_year

        holder_name: None | str
        holder_name = self.holder_name

        is_virtual = self.is_virtual

        chargeable_from: None | str
        if isinstance(self.chargeable_from, datetime.date):
            chargeable_from = self.chargeable_from.isoformat()
        else:
            chargeable_from = self.chargeable_from

        status = self.status.value

        reservation_id: None | str
        reservation_id = self.reservation_id

        tokenized_at: None | str
        if isinstance(self.tokenized_at, datetime.datetime):
            tokenized_at = self.tokenized_at.isoformat()
        else:
            tokenized_at = self.tokenized_at

        deleted_at: None | str
        if isinstance(self.deleted_at, datetime.datetime):
            deleted_at = self.deleted_at.isoformat()
        else:
            deleted_at = self.deleted_at

        reveals = []
        for reveals_item_data in self.reveals:
            reveals_item = reveals_item_data.to_dict()
            reveals.append(reveals_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "token": token,
            "brand": brand,
            "last4": last4,
            "expMonth": exp_month,
            "expYear": exp_year,
            "holderName": holder_name,
            "isVirtual": is_virtual,
            "chargeableFrom": chargeable_from,
            "status": status,
            "reservationId": reservation_id,
            "tokenizedAt": tokenized_at,
            "deletedAt": deleted_at,
            "reveals": reveals,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_card_response_200_reveals_item import GetCardResponse200RevealsItem
        d = dict(src_dict)
        def _parse_token(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        token = _parse_token(d.pop("token"))


        def _parse_brand(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        brand = _parse_brand(d.pop("brand"))


        def _parse_last4(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last4 = _parse_last4(d.pop("last4"))


        def _parse_exp_month(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        exp_month = _parse_exp_month(d.pop("expMonth"))


        def _parse_exp_year(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        exp_year = _parse_exp_year(d.pop("expYear"))


        def _parse_holder_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        holder_name = _parse_holder_name(d.pop("holderName"))


        is_virtual = d.pop("isVirtual")

        def _parse_chargeable_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                chargeable_from_type_0 = isoparse(data).date()



                return chargeable_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        chargeable_from = _parse_chargeable_from(d.pop("chargeableFrom"))


        status = GetCardResponse200Status(d.pop("status"))




        def _parse_reservation_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reservation_id = _parse_reservation_id(d.pop("reservationId"))


        def _parse_tokenized_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tokenized_at_type_0 = isoparse(data)



                return tokenized_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        tokenized_at = _parse_tokenized_at(d.pop("tokenizedAt"))


        def _parse_deleted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deleted_at_type_0 = isoparse(data)



                return deleted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        deleted_at = _parse_deleted_at(d.pop("deletedAt"))


        reveals = []
        _reveals = d.pop("reveals")
        for reveals_item_data in (_reveals):
            reveals_item = GetCardResponse200RevealsItem.from_dict(reveals_item_data)



            reveals.append(reveals_item)


        get_card_response_200 = cls(
            token=token,
            brand=brand,
            last4=last4,
            exp_month=exp_month,
            exp_year=exp_year,
            holder_name=holder_name,
            is_virtual=is_virtual,
            chargeable_from=chargeable_from,
            status=status,
            reservation_id=reservation_id,
            tokenized_at=tokenized_at,
            deleted_at=deleted_at,
            reveals=reveals,
        )


        get_card_response_200.additional_properties = d
        return get_card_response_200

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
