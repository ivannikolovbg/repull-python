from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.length_of_stay_capabilities_discount_min_nights import LengthOfStayCapabilitiesDiscountMinNights
  from ..models.length_of_stay_capabilities_discounts import LengthOfStayCapabilitiesDiscounts
  from ..models.length_of_stay_capabilities_prices import LengthOfStayCapabilitiesPrices





T = TypeVar("T", bound="LengthOfStayCapabilities")



@_attrs_define
class LengthOfStayCapabilities:
    """ Length-of-stay pricing for this listing. `discounts`: the channels `PUT /v1/listings/{id}/pricing/length-of-stay`
    writes to (the listing is connected there). `discountMinNights`: which tiers each channel takes — Airbnb any (2–90
    nights), Booking.com up to 30 nights, Vrbo only 7 and 28. `prices`: whole-stay prices (`PUT
    /v1/listings/{id}/pricing/length-of-stay/prices`, beta) — `enabled` is false until your workspace is on the beta.

        Attributes:
            discounts (LengthOfStayCapabilitiesDiscounts | Unset):
            discount_min_nights (LengthOfStayCapabilitiesDiscountMinNights | Unset):
            prices (LengthOfStayCapabilitiesPrices | Unset):
     """

    discounts: LengthOfStayCapabilitiesDiscounts | Unset = UNSET
    discount_min_nights: LengthOfStayCapabilitiesDiscountMinNights | Unset = UNSET
    prices: LengthOfStayCapabilitiesPrices | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.length_of_stay_capabilities_discount_min_nights import LengthOfStayCapabilitiesDiscountMinNights
        from ..models.length_of_stay_capabilities_discounts import LengthOfStayCapabilitiesDiscounts
        from ..models.length_of_stay_capabilities_prices import LengthOfStayCapabilitiesPrices
        discounts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.discounts, Unset):
            discounts = self.discounts.to_dict()

        discount_min_nights: dict[str, Any] | Unset = UNSET
        if not isinstance(self.discount_min_nights, Unset):
            discount_min_nights = self.discount_min_nights.to_dict()

        prices: dict[str, Any] | Unset = UNSET
        if not isinstance(self.prices, Unset):
            prices = self.prices.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if discounts is not UNSET:
            field_dict["discounts"] = discounts
        if discount_min_nights is not UNSET:
            field_dict["discountMinNights"] = discount_min_nights
        if prices is not UNSET:
            field_dict["prices"] = prices

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.length_of_stay_capabilities_discount_min_nights import LengthOfStayCapabilitiesDiscountMinNights
        from ..models.length_of_stay_capabilities_discounts import LengthOfStayCapabilitiesDiscounts
        from ..models.length_of_stay_capabilities_prices import LengthOfStayCapabilitiesPrices
        d = dict(src_dict)
        _discounts = d.pop("discounts", UNSET)
        discounts: LengthOfStayCapabilitiesDiscounts | Unset
        if isinstance(_discounts,  Unset):
            discounts = UNSET
        else:
            discounts = LengthOfStayCapabilitiesDiscounts.from_dict(_discounts)




        _discount_min_nights = d.pop("discountMinNights", UNSET)
        discount_min_nights: LengthOfStayCapabilitiesDiscountMinNights | Unset
        if isinstance(_discount_min_nights,  Unset):
            discount_min_nights = UNSET
        else:
            discount_min_nights = LengthOfStayCapabilitiesDiscountMinNights.from_dict(_discount_min_nights)




        _prices = d.pop("prices", UNSET)
        prices: LengthOfStayCapabilitiesPrices | Unset
        if isinstance(_prices,  Unset):
            prices = UNSET
        else:
            prices = LengthOfStayCapabilitiesPrices.from_dict(_prices)




        length_of_stay_capabilities = cls(
            discounts=discounts,
            discount_min_nights=discount_min_nights,
            prices=prices,
        )


        length_of_stay_capabilities.additional_properties = d
        return length_of_stay_capabilities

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
