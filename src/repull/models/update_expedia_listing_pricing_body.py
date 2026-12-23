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






T = TypeVar("T", bound="UpdateExpediaListingPricingBody")



@_attrs_define
class UpdateExpediaListingPricingBody:
    """ 
        Attributes:
            dates (list[datetime.date]):
            price (float | Unset): Nightly base price. Expedia is sent it plus the property's Expedia markup.
            min_nights (int | Unset):
            max_nights (int | Unset):
     """

    dates: list[datetime.date]
    price: float | Unset = UNSET
    min_nights: int | Unset = UNSET
    max_nights: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        dates = []
        for dates_item_data in self.dates:
            dates_item = dates_item_data.isoformat()
            dates.append(dates_item)



        price = self.price

        min_nights = self.min_nights

        max_nights = self.max_nights


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "dates": dates,
        })
        if price is not UNSET:
            field_dict["price"] = price
        if min_nights is not UNSET:
            field_dict["minNights"] = min_nights
        if max_nights is not UNSET:
            field_dict["maxNights"] = max_nights

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dates = []
        _dates = d.pop("dates")
        for dates_item_data in (_dates):
            dates_item = isoparse(dates_item_data).date()



            dates.append(dates_item)


        price = d.pop("price", UNSET)

        min_nights = d.pop("minNights", UNSET)

        max_nights = d.pop("maxNights", UNSET)

        update_expedia_listing_pricing_body = cls(
            dates=dates,
            price=price,
            min_nights=min_nights,
            max_nights=max_nights,
        )

        return update_expedia_listing_pricing_body

