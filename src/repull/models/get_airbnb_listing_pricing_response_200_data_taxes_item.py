from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_airbnb_listing_pricing_response_200_data_taxes_item_source import GetAirbnbListingPricingResponse200DataTaxesItemSource
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetAirbnbListingPricingResponse200DataTaxesItem")



@_attrs_define
class GetAirbnbListingPricingResponse200DataTaxesItem:
    """ 
        Attributes:
            amount (float): A percent (`amountType` `percent_*`) or a flat amount in plain currency units (`flat_*`) —
                unlike fees, not micro-units. Example: 13.
            source (GetAirbnbListingPricingResponse200DataTaxesItemSource):
            name (None | str | Unset):  Example: City lodging tax.
            tax_type (str | Unset):  Example: airbnb_collected_tax.
            amount_type (str | Unset): Airbnb's tax amount type, e.g. `percent_per_reservation`, `flat_per_night`,
                `flat_per_guest_per_night`. Example: percent_per_reservation.
            taxable_base (list[str] | Unset): Present on pass-through taxes Airbnb returns it for.
     """

    amount: float
    source: GetAirbnbListingPricingResponse200DataTaxesItemSource
    name: None | str | Unset = UNSET
    tax_type: str | Unset = UNSET
    amount_type: str | Unset = UNSET
    taxable_base: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        source = self.source.value

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        tax_type = self.tax_type

        amount_type = self.amount_type

        taxable_base: list[str] | Unset = UNSET
        if not isinstance(self.taxable_base, Unset):
            taxable_base = self.taxable_base




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "amount": amount,
            "source": source,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if tax_type is not UNSET:
            field_dict["taxType"] = tax_type
        if amount_type is not UNSET:
            field_dict["amountType"] = amount_type
        if taxable_base is not UNSET:
            field_dict["taxableBase"] = taxable_base

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        source = GetAirbnbListingPricingResponse200DataTaxesItemSource(d.pop("source"))




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        tax_type = d.pop("taxType", UNSET)

        amount_type = d.pop("amountType", UNSET)

        taxable_base = cast(list[str], d.pop("taxableBase", UNSET))


        get_airbnb_listing_pricing_response_200_data_taxes_item = cls(
            amount=amount,
            source=source,
            name=name,
            tax_type=tax_type,
            amount_type=amount_type,
            taxable_base=taxable_base,
        )


        get_airbnb_listing_pricing_response_200_data_taxes_item.additional_properties = d
        return get_airbnb_listing_pricing_response_200_data_taxes_item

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
