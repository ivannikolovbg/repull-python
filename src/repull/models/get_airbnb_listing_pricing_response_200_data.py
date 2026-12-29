from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_airbnb_listing_pricing_response_200_data_fees_item import GetAirbnbListingPricingResponse200DataFeesItem
  from ..models.get_airbnb_listing_pricing_response_200_data_model_type_0 import GetAirbnbListingPricingResponse200DataModelType0
  from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0 import GetAirbnbListingPricingResponse200DataPricingType0
  from ..models.get_airbnb_listing_pricing_response_200_data_taxes_item import GetAirbnbListingPricingResponse200DataTaxesItem





T = TypeVar("T", bound="GetAirbnbListingPricingResponse200Data")



@_attrs_define
class GetAirbnbListingPricingResponse200Data:
    """ 
        Attributes:
            model (GetAirbnbListingPricingResponse200DataModelType0 | None): The listing's Airbnb pricing-and-availability
                model; `null` when not known.
            pricing (GetAirbnbListingPricingResponse200DataPricingType0 | None): Repull's copy of the listing's Airbnb
                pricing settings; `null` when none is stored yet.
            fees (list[GetAirbnbListingPricingResponse200DataFeesItem]):
            taxes (list[GetAirbnbListingPricingResponse200DataTaxesItem]):
     """

    model: GetAirbnbListingPricingResponse200DataModelType0 | None
    pricing: GetAirbnbListingPricingResponse200DataPricingType0 | None
    fees: list[GetAirbnbListingPricingResponse200DataFeesItem]
    taxes: list[GetAirbnbListingPricingResponse200DataTaxesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_airbnb_listing_pricing_response_200_data_fees_item import GetAirbnbListingPricingResponse200DataFeesItem
        from ..models.get_airbnb_listing_pricing_response_200_data_model_type_0 import GetAirbnbListingPricingResponse200DataModelType0
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0 import GetAirbnbListingPricingResponse200DataPricingType0
        from ..models.get_airbnb_listing_pricing_response_200_data_taxes_item import GetAirbnbListingPricingResponse200DataTaxesItem
        model: dict[str, Any] | None
        if isinstance(self.model, GetAirbnbListingPricingResponse200DataModelType0):
            model = self.model.to_dict()
        else:
            model = self.model

        pricing: dict[str, Any] | None
        if isinstance(self.pricing, GetAirbnbListingPricingResponse200DataPricingType0):
            pricing = self.pricing.to_dict()
        else:
            pricing = self.pricing

        fees = []
        for fees_item_data in self.fees:
            fees_item = fees_item_data.to_dict()
            fees.append(fees_item)



        taxes = []
        for taxes_item_data in self.taxes:
            taxes_item = taxes_item_data.to_dict()
            taxes.append(taxes_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "model": model,
            "pricing": pricing,
            "fees": fees,
            "taxes": taxes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_airbnb_listing_pricing_response_200_data_fees_item import GetAirbnbListingPricingResponse200DataFeesItem
        from ..models.get_airbnb_listing_pricing_response_200_data_model_type_0 import GetAirbnbListingPricingResponse200DataModelType0
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0 import GetAirbnbListingPricingResponse200DataPricingType0
        from ..models.get_airbnb_listing_pricing_response_200_data_taxes_item import GetAirbnbListingPricingResponse200DataTaxesItem
        d = dict(src_dict)
        def _parse_model(data: object) -> GetAirbnbListingPricingResponse200DataModelType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_type_0 = GetAirbnbListingPricingResponse200DataModelType0.from_dict(data)



                return model_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetAirbnbListingPricingResponse200DataModelType0 | None, data)

        model = _parse_model(d.pop("model"))


        def _parse_pricing(data: object) -> GetAirbnbListingPricingResponse200DataPricingType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pricing_type_0 = GetAirbnbListingPricingResponse200DataPricingType0.from_dict(data)



                return pricing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetAirbnbListingPricingResponse200DataPricingType0 | None, data)

        pricing = _parse_pricing(d.pop("pricing"))


        fees = []
        _fees = d.pop("fees")
        for fees_item_data in (_fees):
            fees_item = GetAirbnbListingPricingResponse200DataFeesItem.from_dict(fees_item_data)



            fees.append(fees_item)


        taxes = []
        _taxes = d.pop("taxes")
        for taxes_item_data in (_taxes):
            taxes_item = GetAirbnbListingPricingResponse200DataTaxesItem.from_dict(taxes_item_data)



            taxes.append(taxes_item)


        get_airbnb_listing_pricing_response_200_data = cls(
            model=model,
            pricing=pricing,
            fees=fees,
            taxes=taxes,
        )


        get_airbnb_listing_pricing_response_200_data.additional_properties = d
        return get_airbnb_listing_pricing_response_200_data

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
