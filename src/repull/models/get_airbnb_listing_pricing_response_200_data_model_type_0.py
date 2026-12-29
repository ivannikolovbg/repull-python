from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_airbnb_listing_pricing_response_200_data_model_type_0_model_type import GetAirbnbListingPricingResponse200DataModelType0ModelType
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="GetAirbnbListingPricingResponse200DataModelType0")



@_attrs_define
class GetAirbnbListingPricingResponse200DataModelType0:
    """ The listing's Airbnb pricing-and-availability model; `null` when not known.

        Attributes:
            model_type (GetAirbnbListingPricingResponse200DataModelType0ModelType | Unset):
            in_model_transition (bool | Unset):
            updated_at (datetime.datetime | None | Unset):
     """

    model_type: GetAirbnbListingPricingResponse200DataModelType0ModelType | Unset = UNSET
    in_model_transition: bool | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        model_type: str | Unset = UNSET
        if not isinstance(self.model_type, Unset):
            model_type = self.model_type.value


        in_model_transition = self.in_model_transition

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if model_type is not UNSET:
            field_dict["modelType"] = model_type
        if in_model_transition is not UNSET:
            field_dict["inModelTransition"] = in_model_transition
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _model_type = d.pop("modelType", UNSET)
        model_type: GetAirbnbListingPricingResponse200DataModelType0ModelType | Unset
        if isinstance(_model_type,  Unset):
            model_type = UNSET
        else:
            model_type = GetAirbnbListingPricingResponse200DataModelType0ModelType(_model_type)




        in_model_transition = d.pop("inModelTransition", UNSET)

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = isoparse(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        get_airbnb_listing_pricing_response_200_data_model_type_0 = cls(
            model_type=model_type,
            in_model_transition=in_model_transition,
            updated_at=updated_at,
        )


        get_airbnb_listing_pricing_response_200_data_model_type_0.additional_properties = d
        return get_airbnb_listing_pricing_response_200_data_model_type_0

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
