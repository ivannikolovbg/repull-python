from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_optimize_feature import AirbnbOptimizeFeature
  from ..models.airbnb_optimize_hold import AirbnbOptimizeHold
  from ..models.airbnb_optimize_opportunity import AirbnbOptimizeOpportunity





T = TypeVar("T", bound="AirbnbOptimizeListingResponseData")



@_attrs_define
class AirbnbOptimizeListingResponseData:
    """ 
        Attributes:
            listing_id (str):  Example: 12345.
            airbnb_listing_id (None | str):  Example: 1234567890123456789.
            feature (AirbnbOptimizeFeature): Whether Airbnb has switched Optimize for Airbnb on. Airbnb enables it per
                Airbnb account; until then there are no opportunities and opting in answers `409 optimize_not_enabled`.
            opportunities (list[AirbnbOptimizeOpportunity]):
            holds (list[AirbnbOptimizeHold]): The listing's active holds.
     """

    listing_id: str
    airbnb_listing_id: None | str
    feature: AirbnbOptimizeFeature
    opportunities: list[AirbnbOptimizeOpportunity]
    holds: list[AirbnbOptimizeHold]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_feature import AirbnbOptimizeFeature
        from ..models.airbnb_optimize_hold import AirbnbOptimizeHold
        from ..models.airbnb_optimize_opportunity import AirbnbOptimizeOpportunity
        listing_id = self.listing_id

        airbnb_listing_id: None | str
        airbnb_listing_id = self.airbnb_listing_id

        feature = self.feature.to_dict()

        opportunities = []
        for opportunities_item_data in self.opportunities:
            opportunities_item = opportunities_item_data.to_dict()
            opportunities.append(opportunities_item)



        holds = []
        for holds_item_data in self.holds:
            holds_item = holds_item_data.to_dict()
            holds.append(holds_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "airbnbListingId": airbnb_listing_id,
            "feature": feature,
            "opportunities": opportunities,
            "holds": holds,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_feature import AirbnbOptimizeFeature
        from ..models.airbnb_optimize_hold import AirbnbOptimizeHold
        from ..models.airbnb_optimize_opportunity import AirbnbOptimizeOpportunity
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        def _parse_airbnb_listing_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        airbnb_listing_id = _parse_airbnb_listing_id(d.pop("airbnbListingId"))


        feature = AirbnbOptimizeFeature.from_dict(d.pop("feature"))




        opportunities = []
        _opportunities = d.pop("opportunities")
        for opportunities_item_data in (_opportunities):
            opportunities_item = AirbnbOptimizeOpportunity.from_dict(opportunities_item_data)



            opportunities.append(opportunities_item)


        holds = []
        _holds = d.pop("holds")
        for holds_item_data in (_holds):
            holds_item = AirbnbOptimizeHold.from_dict(holds_item_data)



            holds.append(holds_item)


        airbnb_optimize_listing_response_data = cls(
            listing_id=listing_id,
            airbnb_listing_id=airbnb_listing_id,
            feature=feature,
            opportunities=opportunities,
            holds=holds,
        )


        airbnb_optimize_listing_response_data.additional_properties = d
        return airbnb_optimize_listing_response_data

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
