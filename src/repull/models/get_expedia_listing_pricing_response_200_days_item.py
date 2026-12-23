from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="GetExpediaListingPricingResponse200DaysItem")



@_attrs_define
class GetExpediaListingPricingResponse200DaysItem:
    """ 
        Attributes:
            date (datetime.date | Unset):
            price (float | None | Unset): The price Expedia sells this unit's night at, as the Expedia push sends it: the
                listing's Expedia price when set, else its base price plus the property's Expedia markup (a 177 base with an 18%
                markup is 208.86).
            base_price (float | None | Unset): The calendar's nightly base price, before the Expedia markup.
            min_nights (int | None | Unset):
            max_nights (int | None | Unset):
     """

    date: datetime.date | Unset = UNSET
    price: float | None | Unset = UNSET
    base_price: float | None | Unset = UNSET
    min_nights: int | None | Unset = UNSET
    max_nights: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        base_price: float | None | Unset
        if isinstance(self.base_price, Unset):
            base_price = UNSET
        else:
            base_price = self.base_price

        min_nights: int | None | Unset
        if isinstance(self.min_nights, Unset):
            min_nights = UNSET
        else:
            min_nights = self.min_nights

        max_nights: int | None | Unset
        if isinstance(self.max_nights, Unset):
            max_nights = UNSET
        else:
            max_nights = self.max_nights


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if price is not UNSET:
            field_dict["price"] = price
        if base_price is not UNSET:
            field_dict["basePrice"] = base_price
        if min_nights is not UNSET:
            field_dict["minNights"] = min_nights
        if max_nights is not UNSET:
            field_dict["maxNights"] = max_nights

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = isoparse(_date).date()




        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))


        def _parse_base_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        base_price = _parse_base_price(d.pop("basePrice", UNSET))


        def _parse_min_nights(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_nights = _parse_min_nights(d.pop("minNights", UNSET))


        def _parse_max_nights(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_nights = _parse_max_nights(d.pop("maxNights", UNSET))


        get_expedia_listing_pricing_response_200_days_item = cls(
            date=date,
            price=price,
            base_price=base_price,
            min_nights=min_nights,
            max_nights=max_nights,
        )


        get_expedia_listing_pricing_response_200_days_item.additional_properties = d
        return get_expedia_listing_pricing_response_200_days_item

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
