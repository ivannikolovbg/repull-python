from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_create_response_reservations_item_unit_type_0 import ReservationCreateResponseReservationsItemUnitType0





T = TypeVar("T", bound="ReservationCreateResponseReservationsItem")



@_attrs_define
class ReservationCreateResponseReservationsItem:
    """ 
        Attributes:
            id (None | str | Unset):  Example: 215709.
            confirmation_code (None | str | Unset):  Example: CB3279855914878-2.
            listing_id (None | str | Unset):  Example: 30909.
            status (None | str | Unset):  Example: confirmed.
            unit (None | ReservationCreateResponseReservationsItemUnitType0 | Unset):
            total_price (float | None | Unset):
     """

    id: None | str | Unset = UNSET
    confirmation_code: None | str | Unset = UNSET
    listing_id: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    unit: None | ReservationCreateResponseReservationsItemUnitType0 | Unset = UNSET
    total_price: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_create_response_reservations_item_unit_type_0 import ReservationCreateResponseReservationsItemUnitType0
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        confirmation_code: None | str | Unset
        if isinstance(self.confirmation_code, Unset):
            confirmation_code = UNSET
        else:
            confirmation_code = self.confirmation_code

        listing_id: None | str | Unset
        if isinstance(self.listing_id, Unset):
            listing_id = UNSET
        else:
            listing_id = self.listing_id

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        unit: dict[str, Any] | None | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        elif isinstance(self.unit, ReservationCreateResponseReservationsItemUnitType0):
            unit = self.unit.to_dict()
        else:
            unit = self.unit

        total_price: float | None | Unset
        if isinstance(self.total_price, Unset):
            total_price = UNSET
        else:
            total_price = self.total_price


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if confirmation_code is not UNSET:
            field_dict["confirmationCode"] = confirmation_code
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if status is not UNSET:
            field_dict["status"] = status
        if unit is not UNSET:
            field_dict["unit"] = unit
        if total_price is not UNSET:
            field_dict["totalPrice"] = total_price

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_create_response_reservations_item_unit_type_0 import ReservationCreateResponseReservationsItemUnitType0
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        def _parse_confirmation_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        confirmation_code = _parse_confirmation_code(d.pop("confirmationCode", UNSET))


        def _parse_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_id = _parse_listing_id(d.pop("listingId", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_unit(data: object) -> None | ReservationCreateResponseReservationsItemUnitType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_type_0 = ReservationCreateResponseReservationsItemUnitType0.from_dict(data)



                return unit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationCreateResponseReservationsItemUnitType0 | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        def _parse_total_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_price = _parse_total_price(d.pop("totalPrice", UNSET))


        reservation_create_response_reservations_item = cls(
            id=id,
            confirmation_code=confirmation_code,
            listing_id=listing_id,
            status=status,
            unit=unit,
            total_price=total_price,
        )


        reservation_create_response_reservations_item.additional_properties = d
        return reservation_create_response_reservations_item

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
