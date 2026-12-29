from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_standard_fees_type_0_item_amount_type import GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemAmountType
from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_standard_fees_type_0_item_charge_period import GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemChargePeriod
from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_standard_fees_type_0_item_charge_type import GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemChargeType






T = TypeVar("T", bound="GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item")



@_attrs_define
class GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item:
    """ 
        Attributes:
            fee_type (str): Airbnb's fee type. Example: PASS_THROUGH_CLEANING_FEE.
            amount (float): Airbnb's units, unchanged by Repull: with `amountType` / `amount_type` `flat` the amount is in
                **micro-units of the listing currency** (amount × 1,000,000, so `180000000` is 180.00 in `listingCurrency`);
                with `percent` it is a whole percent (`10` = 10%). Example: 180000000.
            amount_type (GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemAmountType):
            charge_type (GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemChargeType): Per stay group,
                per guest, or per pet.
            charge_period (GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemChargePeriod): Once per
                booking, or per night.
            offline (bool): Collected by the host outside Airbnb (e.g. a security deposit).
     """

    fee_type: str
    amount: float
    amount_type: GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemAmountType
    charge_type: GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemChargeType
    charge_period: GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemChargePeriod
    offline: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        fee_type = self.fee_type

        amount = self.amount

        amount_type = self.amount_type.value

        charge_type = self.charge_type.value

        charge_period = self.charge_period.value

        offline = self.offline


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "feeType": fee_type,
            "amount": amount,
            "amountType": amount_type,
            "chargeType": charge_type,
            "chargePeriod": charge_period,
            "offline": offline,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        fee_type = d.pop("feeType")

        amount = d.pop("amount")

        amount_type = GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemAmountType(d.pop("amountType"))




        charge_type = GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemChargeType(d.pop("chargeType"))




        charge_period = GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemChargePeriod(d.pop("chargePeriod"))




        offline = d.pop("offline")

        get_airbnb_listing_pricing_response_200_data_pricing_type_0_standard_fees_type_0_item = cls(
            fee_type=fee_type,
            amount=amount,
            amount_type=amount_type,
            charge_type=charge_type,
            charge_period=charge_period,
            offline=offline,
        )


        get_airbnb_listing_pricing_response_200_data_pricing_type_0_standard_fees_type_0_item.additional_properties = d
        return get_airbnb_listing_pricing_response_200_data_pricing_type_0_standard_fees_type_0_item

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
