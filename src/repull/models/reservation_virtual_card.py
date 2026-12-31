from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="ReservationVirtualCard")



@_attrs_define
class ReservationVirtualCard:
    """ Summary of the virtual card the channel issued to pay the property. The reservation never carries the full card
    number or security code: when Repull holds them, `detailsAvailable` is `true` and `GET
    /v1/reservations/{id}/virtual-card` (`detailsUrl`) returns the full card. A field is `null` when the channel did not
    share it — a card can be known to exist while its details are not.

        Attributes:
            last4 (None | str): Last 4 digits of the card number. Example: 4444.
            brand (None | str): Card brand as the channel reports it. Example: Mastercard.
            activates_on (datetime.date | None): First day the card can be charged (YYYY-MM-DD). Example: 2027-02-12.
            expires_on (datetime.date | None): Last day the card can be charged (YYYY-MM-DD). Example: 2027-02-28.
            details_available (bool): `true` when the full card (number, expiry, security code) can be read with `GET
                /v1/reservations/{id}/virtual-card`. Example: True.
            details_url (None | str): The path that returns the full card, when `detailsAvailable`. `null` otherwise.
                Example: /v1/reservations/987610/virtual-card.
     """

    last4: None | str
    brand: None | str
    activates_on: datetime.date | None
    expires_on: datetime.date | None
    details_available: bool
    details_url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        last4: None | str
        last4 = self.last4

        brand: None | str
        brand = self.brand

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

        details_available = self.details_available

        details_url: None | str
        details_url = self.details_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "last4": last4,
            "brand": brand,
            "activatesOn": activates_on,
            "expiresOn": expires_on,
            "detailsAvailable": details_available,
            "detailsUrl": details_url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_last4(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last4 = _parse_last4(d.pop("last4"))


        def _parse_brand(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        brand = _parse_brand(d.pop("brand"))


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


        details_available = d.pop("detailsAvailable")

        def _parse_details_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        details_url = _parse_details_url(d.pop("detailsUrl"))


        reservation_virtual_card = cls(
            last4=last4,
            brand=brand,
            activates_on=activates_on,
            expires_on=expires_on,
            details_available=details_available,
            details_url=details_url,
        )


        reservation_virtual_card.additional_properties = d
        return reservation_virtual_card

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
