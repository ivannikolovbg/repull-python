from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_length_of_stay_discounts_response_200_data_results_item_promotions_item_action import SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItemAction
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItem")



@_attrs_define
class SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItem:
    """ 
        Attributes:
            min_nights (int | Unset):
            percent (int | Unset):
            action (SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItemAction | Unset):
            promotion_id (int | None | Unset): The id in `GET /v1/listings/{id}/promotions`.
            external_id (None | str | Unset): Booking.com's promotion id.
            error (str | Unset):
     """

    min_nights: int | Unset = UNSET
    percent: int | Unset = UNSET
    action: SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItemAction | Unset = UNSET
    promotion_id: int | None | Unset = UNSET
    external_id: None | str | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        min_nights = self.min_nights

        percent = self.percent

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value


        promotion_id: int | None | Unset
        if isinstance(self.promotion_id, Unset):
            promotion_id = UNSET
        else:
            promotion_id = self.promotion_id

        external_id: None | str | Unset
        if isinstance(self.external_id, Unset):
            external_id = UNSET
        else:
            external_id = self.external_id

        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if min_nights is not UNSET:
            field_dict["minNights"] = min_nights
        if percent is not UNSET:
            field_dict["percent"] = percent
        if action is not UNSET:
            field_dict["action"] = action
        if promotion_id is not UNSET:
            field_dict["promotionId"] = promotion_id
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_nights = d.pop("minNights", UNSET)

        percent = d.pop("percent", UNSET)

        _action = d.pop("action", UNSET)
        action: SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItemAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItemAction(_action)




        def _parse_promotion_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        promotion_id = _parse_promotion_id(d.pop("promotionId", UNSET))


        def _parse_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_id = _parse_external_id(d.pop("externalId", UNSET))


        error = d.pop("error", UNSET)

        set_length_of_stay_discounts_response_200_data_results_item_promotions_item = cls(
            min_nights=min_nights,
            percent=percent,
            action=action,
            promotion_id=promotion_id,
            external_id=external_id,
            error=error,
        )


        set_length_of_stay_discounts_response_200_data_results_item_promotions_item.additional_properties = d
        return set_length_of_stay_discounts_response_200_data_results_item_promotions_item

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
