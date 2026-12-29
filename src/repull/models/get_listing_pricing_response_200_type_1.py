from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_pricing_response_200_type_1_pricing_model import GetListingPricingResponse200Type1PricingModel
from ..models.get_listing_pricing_response_200_type_1_type import GetListingPricingResponse200Type1Type
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_pricing_response_200_type_1_data_type_0 import GetListingPricingResponse200Type1DataType0





T = TypeVar("T", bound="GetListingPricingResponse200Type1")



@_attrs_define
class GetListingPricingResponse200Type1:
    """ 
        Attributes:
            listing_id (str):  Example: 98765.
            type_ (GetListingPricingResponse200Type1Type):
            pricing_model (GetListingPricingResponse200Type1PricingModel): From the listing's Airbnb pricing model:
                `STANDARD` → standard, `LOS_RECORD` → los.
            account (str):  Example: airbnb:11122233.
            data (GetListingPricingResponse200Type1DataType0 | None): Airbnb's timeline of the listing, as Airbnb returns it
                (keys camelCased). `null` on a PUT whose read-back failed.
            applied (int | Unset): PUT only: how many timeline entries were sent to Airbnb.
            verified (bool | Unset): PUT only: whether the timeline in `data` was read back from Airbnb after the write.
     """

    listing_id: str
    type_: GetListingPricingResponse200Type1Type
    pricing_model: GetListingPricingResponse200Type1PricingModel
    account: str
    data: GetListingPricingResponse200Type1DataType0 | None
    applied: int | Unset = UNSET
    verified: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_pricing_response_200_type_1_data_type_0 import GetListingPricingResponse200Type1DataType0
        listing_id = self.listing_id

        type_ = self.type_.value

        pricing_model = self.pricing_model.value

        account = self.account

        data: dict[str, Any] | None
        if isinstance(self.data, GetListingPricingResponse200Type1DataType0):
            data = self.data.to_dict()
        else:
            data = self.data

        applied = self.applied

        verified = self.verified


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "type": type_,
            "pricingModel": pricing_model,
            "account": account,
            "data": data,
        })
        if applied is not UNSET:
            field_dict["applied"] = applied
        if verified is not UNSET:
            field_dict["verified"] = verified

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_pricing_response_200_type_1_data_type_0 import GetListingPricingResponse200Type1DataType0
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        type_ = GetListingPricingResponse200Type1Type(d.pop("type"))




        pricing_model = GetListingPricingResponse200Type1PricingModel(d.pop("pricingModel"))




        account = d.pop("account")

        def _parse_data(data: object) -> GetListingPricingResponse200Type1DataType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_0 = GetListingPricingResponse200Type1DataType0.from_dict(data)



                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetListingPricingResponse200Type1DataType0 | None, data)

        data = _parse_data(d.pop("data"))


        applied = d.pop("applied", UNSET)

        verified = d.pop("verified", UNSET)

        get_listing_pricing_response_200_type_1 = cls(
            listing_id=listing_id,
            type_=type_,
            pricing_model=pricing_model,
            account=account,
            data=data,
            applied=applied,
            verified=verified,
        )


        get_listing_pricing_response_200_type_1.additional_properties = d
        return get_listing_pricing_response_200_type_1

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
