from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_length_of_stay_discounts_response_200_data_results_item_channel import SetLengthOfStayDiscountsResponse200DataResultsItemChannel
from ..models.set_length_of_stay_discounts_response_200_data_results_item_status import SetLengthOfStayDiscountsResponse200DataResultsItemStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_length_of_stay_discounts_response_200_data_results_item_discounts_item import SetLengthOfStayDiscountsResponse200DataResultsItemDiscountsItem
  from ..models.set_length_of_stay_discounts_response_200_data_results_item_error import SetLengthOfStayDiscountsResponse200DataResultsItemError
  from ..models.set_length_of_stay_discounts_response_200_data_results_item_promotions_item import SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItem





T = TypeVar("T", bound="SetLengthOfStayDiscountsResponse200DataResultsItem")



@_attrs_define
class SetLengthOfStayDiscountsResponse200DataResultsItem:
    """ 
        Attributes:
            channel (SetLengthOfStayDiscountsResponse200DataResultsItemChannel | Unset):
            status (SetLengthOfStayDiscountsResponse200DataResultsItemStatus | Unset): `accepted`: the channel has the tiers
                (Airbnb is read back to confirm). `failed`: see `error`; the other channels are not undone.
            discounts (list[SetLengthOfStayDiscountsResponse200DataResultsItemDiscountsItem] | Unset): The tiers this
                channel has after the write.
            promotions (list[SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItem] | Unset): Booking.com: one
                promotion per tier on the listing's room. They appear in `GET /v1/listings/{id}/promotions` with a `managedKey`
                and can only be changed here.
            channel_listing_ids (list[str] | Unset):
            error (SetLengthOfStayDiscountsResponse200DataResultsItemError | Unset):
     """

    channel: SetLengthOfStayDiscountsResponse200DataResultsItemChannel | Unset = UNSET
    status: SetLengthOfStayDiscountsResponse200DataResultsItemStatus | Unset = UNSET
    discounts: list[SetLengthOfStayDiscountsResponse200DataResultsItemDiscountsItem] | Unset = UNSET
    promotions: list[SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItem] | Unset = UNSET
    channel_listing_ids: list[str] | Unset = UNSET
    error: SetLengthOfStayDiscountsResponse200DataResultsItemError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_length_of_stay_discounts_response_200_data_results_item_discounts_item import SetLengthOfStayDiscountsResponse200DataResultsItemDiscountsItem
        from ..models.set_length_of_stay_discounts_response_200_data_results_item_error import SetLengthOfStayDiscountsResponse200DataResultsItemError
        from ..models.set_length_of_stay_discounts_response_200_data_results_item_promotions_item import SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItem
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        discounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.discounts, Unset):
            discounts = []
            for discounts_item_data in self.discounts:
                discounts_item = discounts_item_data.to_dict()
                discounts.append(discounts_item)



        promotions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.promotions, Unset):
            promotions = []
            for promotions_item_data in self.promotions:
                promotions_item = promotions_item_data.to_dict()
                promotions.append(promotions_item)



        channel_listing_ids: list[str] | Unset = UNSET
        if not isinstance(self.channel_listing_ids, Unset):
            channel_listing_ids = self.channel_listing_ids



        error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if status is not UNSET:
            field_dict["status"] = status
        if discounts is not UNSET:
            field_dict["discounts"] = discounts
        if promotions is not UNSET:
            field_dict["promotions"] = promotions
        if channel_listing_ids is not UNSET:
            field_dict["channelListingIds"] = channel_listing_ids
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_length_of_stay_discounts_response_200_data_results_item_discounts_item import SetLengthOfStayDiscountsResponse200DataResultsItemDiscountsItem
        from ..models.set_length_of_stay_discounts_response_200_data_results_item_error import SetLengthOfStayDiscountsResponse200DataResultsItemError
        from ..models.set_length_of_stay_discounts_response_200_data_results_item_promotions_item import SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItem
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: SetLengthOfStayDiscountsResponse200DataResultsItemChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = SetLengthOfStayDiscountsResponse200DataResultsItemChannel(_channel)




        _status = d.pop("status", UNSET)
        status: SetLengthOfStayDiscountsResponse200DataResultsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = SetLengthOfStayDiscountsResponse200DataResultsItemStatus(_status)




        _discounts = d.pop("discounts", UNSET)
        discounts: list[SetLengthOfStayDiscountsResponse200DataResultsItemDiscountsItem] | Unset = UNSET
        if _discounts is not UNSET:
            discounts = []
            for discounts_item_data in _discounts:
                discounts_item = SetLengthOfStayDiscountsResponse200DataResultsItemDiscountsItem.from_dict(discounts_item_data)



                discounts.append(discounts_item)


        _promotions = d.pop("promotions", UNSET)
        promotions: list[SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItem] | Unset = UNSET
        if _promotions is not UNSET:
            promotions = []
            for promotions_item_data in _promotions:
                promotions_item = SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItem.from_dict(promotions_item_data)



                promotions.append(promotions_item)


        channel_listing_ids = cast(list[str], d.pop("channelListingIds", UNSET))


        _error = d.pop("error", UNSET)
        error: SetLengthOfStayDiscountsResponse200DataResultsItemError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = SetLengthOfStayDiscountsResponse200DataResultsItemError.from_dict(_error)




        set_length_of_stay_discounts_response_200_data_results_item = cls(
            channel=channel,
            status=status,
            discounts=discounts,
            promotions=promotions,
            channel_listing_ids=channel_listing_ids,
            error=error,
        )


        set_length_of_stay_discounts_response_200_data_results_item.additional_properties = d
        return set_length_of_stay_discounts_response_200_data_results_item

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
