from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_optimize_opportunities_refreshed_payload_counts import AirbnbOptimizeOpportunitiesRefreshedPayloadCounts
  from ..models.airbnb_optimize_opportunities_refreshed_payload_opportunities_item import AirbnbOptimizeOpportunitiesRefreshedPayloadOpportunitiesItem
  from ..models.listing_webhook_object import ListingWebhookObject





T = TypeVar("T", bound="AirbnbOptimizeOpportunitiesRefreshedPayload")



@_attrs_define
class AirbnbOptimizeOpportunitiesRefreshedPayload:
    """ Payload for `airbnb.optimize.opportunities_refreshed`: Airbnb added, changed or withdrew Optimize for Airbnb
    opportunities for a listing. `opportunities` are the listing's current ones; read their state and decisions with
    `GET /v1/channels/airbnb/listings/{id}/optimize`. Guide: https://repull.dev/docs/channels/airbnb-optimize.

        Attributes:
            object_ (ListingWebhookObject): The listing, in the shape `GET /v1/listings/{id}` returns. Hydrated at delivery,
                so a receiver gets the listing rather than a reason to fetch one.
            counts (AirbnbOptimizeOpportunitiesRefreshedPayloadCounts):
            opportunities (list[AirbnbOptimizeOpportunitiesRefreshedPayloadOpportunitiesItem]):
            removed_opportunity_ids (list[str]): Opportunities Airbnb withdrew in this refresh. Holds of a withdrawn
                opportunity are released and its free nights reopen.
            refreshed_at (datetime.datetime):
     """

    object_: ListingWebhookObject
    counts: AirbnbOptimizeOpportunitiesRefreshedPayloadCounts
    opportunities: list[AirbnbOptimizeOpportunitiesRefreshedPayloadOpportunitiesItem]
    removed_opportunity_ids: list[str]
    refreshed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_opportunities_refreshed_payload_counts import AirbnbOptimizeOpportunitiesRefreshedPayloadCounts
        from ..models.airbnb_optimize_opportunities_refreshed_payload_opportunities_item import AirbnbOptimizeOpportunitiesRefreshedPayloadOpportunitiesItem
        from ..models.listing_webhook_object import ListingWebhookObject
        object_ = self.object_.to_dict()

        counts = self.counts.to_dict()

        opportunities = []
        for opportunities_item_data in self.opportunities:
            opportunities_item = opportunities_item_data.to_dict()
            opportunities.append(opportunities_item)



        removed_opportunity_ids = self.removed_opportunity_ids



        refreshed_at = self.refreshed_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "object": object_,
            "counts": counts,
            "opportunities": opportunities,
            "removedOpportunityIds": removed_opportunity_ids,
            "refreshedAt": refreshed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_opportunities_refreshed_payload_counts import AirbnbOptimizeOpportunitiesRefreshedPayloadCounts
        from ..models.airbnb_optimize_opportunities_refreshed_payload_opportunities_item import AirbnbOptimizeOpportunitiesRefreshedPayloadOpportunitiesItem
        from ..models.listing_webhook_object import ListingWebhookObject
        d = dict(src_dict)
        object_ = ListingWebhookObject.from_dict(d.pop("object"))




        counts = AirbnbOptimizeOpportunitiesRefreshedPayloadCounts.from_dict(d.pop("counts"))




        opportunities = []
        _opportunities = d.pop("opportunities")
        for opportunities_item_data in (_opportunities):
            opportunities_item = AirbnbOptimizeOpportunitiesRefreshedPayloadOpportunitiesItem.from_dict(opportunities_item_data)



            opportunities.append(opportunities_item)


        removed_opportunity_ids = cast(list[str], d.pop("removedOpportunityIds"))


        refreshed_at = isoparse(d.pop("refreshedAt"))




        airbnb_optimize_opportunities_refreshed_payload = cls(
            object_=object_,
            counts=counts,
            opportunities=opportunities,
            removed_opportunity_ids=removed_opportunity_ids,
            refreshed_at=refreshed_at,
        )


        airbnb_optimize_opportunities_refreshed_payload.additional_properties = d
        return airbnb_optimize_opportunities_refreshed_payload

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
