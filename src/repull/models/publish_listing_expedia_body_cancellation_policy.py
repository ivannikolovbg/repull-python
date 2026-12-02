from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.publish_listing_expedia_body_cancellation_policy_window_type_0 import PublishListingExpediaBodyCancellationPolicyWindowType0
from ..models.publish_listing_expedia_body_cancellation_policy_window_type_1 import PublishListingExpediaBodyCancellationPolicyWindowType1
from typing import cast






T = TypeVar("T", bound="PublishListingExpediaBodyCancellationPolicy")



@_attrs_define
class PublishListingExpediaBodyCancellationPolicy:
    """ 
        Attributes:
            window (PublishListingExpediaBodyCancellationPolicyWindowType0 |
                PublishListingExpediaBodyCancellationPolicyWindowType1):
     """

    window: PublishListingExpediaBodyCancellationPolicyWindowType0 | PublishListingExpediaBodyCancellationPolicyWindowType1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        window: int | str
        if isinstance(self.window, PublishListingExpediaBodyCancellationPolicyWindowType0):
            window = self.window.value
        else:
            window = self.window.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "window": window,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_window(data: object) -> PublishListingExpediaBodyCancellationPolicyWindowType0 | PublishListingExpediaBodyCancellationPolicyWindowType1:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                window_type_0 = PublishListingExpediaBodyCancellationPolicyWindowType0(data)



                return window_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, str):
                raise TypeError()
            window_type_1 = PublishListingExpediaBodyCancellationPolicyWindowType1(data)



            return window_type_1

        window = _parse_window(d.pop("window"))


        publish_listing_expedia_body_cancellation_policy = cls(
            window=window,
        )


        publish_listing_expedia_body_cancellation_policy.additional_properties = d
        return publish_listing_expedia_body_cancellation_policy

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
