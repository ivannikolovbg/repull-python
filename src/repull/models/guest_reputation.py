from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.guest_reputation_channel import GuestReputationChannel
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.guest_reputation_category_ratings_item import GuestReputationCategoryRatingsItem





T = TypeVar("T", bound="GuestReputation")



@_attrs_define
class GuestReputation:
    """ A guest's Airbnb reputation, from Airbnb's reservation data (`guest_reputation`, `guest_joined_at`,
    `is_guest_verified`).

        Attributes:
            channel (GuestReputationChannel | Unset):
            verified (bool | None | Unset): Airbnb's `is_guest_verified`; `null` when Airbnb did not say.
            review_score (float | None | Unset): Average of the category ratings (1–5). `null` when the guest has no
                ratings. Example: 4.9.
            review_count (int | Unset): Reviews the guest received as the primary booker. `0` when Airbnb reports none.
                Example: 7.
            category_ratings (list[GuestReputationCategoryRatingsItem] | Unset):
            joined_at (None | str | Unset): Year and month the guest joined Airbnb. Example: 2021-04.
            observed_at (datetime.datetime | None | Unset): When Repull read it from Airbnb.
     """

    channel: GuestReputationChannel | Unset = UNSET
    verified: bool | None | Unset = UNSET
    review_score: float | None | Unset = UNSET
    review_count: int | Unset = UNSET
    category_ratings: list[GuestReputationCategoryRatingsItem] | Unset = UNSET
    joined_at: None | str | Unset = UNSET
    observed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.guest_reputation_category_ratings_item import GuestReputationCategoryRatingsItem
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        verified: bool | None | Unset
        if isinstance(self.verified, Unset):
            verified = UNSET
        else:
            verified = self.verified

        review_score: float | None | Unset
        if isinstance(self.review_score, Unset):
            review_score = UNSET
        else:
            review_score = self.review_score

        review_count = self.review_count

        category_ratings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.category_ratings, Unset):
            category_ratings = []
            for category_ratings_item_data in self.category_ratings:
                category_ratings_item = category_ratings_item_data.to_dict()
                category_ratings.append(category_ratings_item)



        joined_at: None | str | Unset
        if isinstance(self.joined_at, Unset):
            joined_at = UNSET
        else:
            joined_at = self.joined_at

        observed_at: None | str | Unset
        if isinstance(self.observed_at, Unset):
            observed_at = UNSET
        elif isinstance(self.observed_at, datetime.datetime):
            observed_at = self.observed_at.isoformat()
        else:
            observed_at = self.observed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if verified is not UNSET:
            field_dict["verified"] = verified
        if review_score is not UNSET:
            field_dict["reviewScore"] = review_score
        if review_count is not UNSET:
            field_dict["reviewCount"] = review_count
        if category_ratings is not UNSET:
            field_dict["categoryRatings"] = category_ratings
        if joined_at is not UNSET:
            field_dict["joinedAt"] = joined_at
        if observed_at is not UNSET:
            field_dict["observedAt"] = observed_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.guest_reputation_category_ratings_item import GuestReputationCategoryRatingsItem
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: GuestReputationChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = GuestReputationChannel(_channel)




        def _parse_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        verified = _parse_verified(d.pop("verified", UNSET))


        def _parse_review_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        review_score = _parse_review_score(d.pop("reviewScore", UNSET))


        review_count = d.pop("reviewCount", UNSET)

        _category_ratings = d.pop("categoryRatings", UNSET)
        category_ratings: list[GuestReputationCategoryRatingsItem] | Unset = UNSET
        if _category_ratings is not UNSET:
            category_ratings = []
            for category_ratings_item_data in _category_ratings:
                category_ratings_item = GuestReputationCategoryRatingsItem.from_dict(category_ratings_item_data)



                category_ratings.append(category_ratings_item)


        def _parse_joined_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        joined_at = _parse_joined_at(d.pop("joinedAt", UNSET))


        def _parse_observed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                observed_at_type_0 = isoparse(data)



                return observed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        observed_at = _parse_observed_at(d.pop("observedAt", UNSET))


        guest_reputation = cls(
            channel=channel,
            verified=verified,
            review_score=review_score,
            review_count=review_count,
            category_ratings=category_ratings,
            joined_at=joined_at,
            observed_at=observed_at,
        )


        guest_reputation.additional_properties = d
        return guest_reputation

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
